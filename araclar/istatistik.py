"""Paylaşılan Reels ve hikâyelerin Instagram istatistiklerini çeker → veri/istatistik.json

Anahtarı yalnızca OKUR: paylaşmaz, silmez, yenilemez. Eski ölçümler "gecmis" içinde günlük olarak tutulur,
böylece bir videonun izlenmesinin günden güne nasıl büyüdüğü görülür.
Kullanım: IG_TOKEN=… python araclar/istatistik.py
"""
import json, os, sys
from datetime import datetime
import requests
import instagram as ig

KAYIT = os.path.join(ig.KOK, 'yayinlananlar.json')
CIKTI = os.path.join(ig.KOK, 'veri', 'istatistik.json')
REELS = ['views', 'reach', 'likes', 'comments', 'shares', 'saved', 'total_interactions', 'ig_reels_avg_watch_time',
         'ig_reels_video_view_total_time']
HIKAYE = ['views', 'reach', 'replies', 'shares', 'total_interactions']
SAATLIK = 24  # hikâyenin ölçümleri 24 saat sonra API'den silinir


def _deger(oge):
    if oge.get('values'):
        return oge['values'][0].get('value')
    return oge.get('total_value', {}).get('value')


def olcumler(medya, metrikler, token):
    """Hepsini tek istekte ister; biri desteklenmiyorsa tek tek dener. Döner: (ölçümler, son hata)"""
    def iste(liste):
        return requests.get(f'{ig.API}/{medya}/insights', params={'metric': ','.join(liste), 'access_token': token}, timeout=30)
    r = iste(metrikler)
    if r.status_code == 200:
        return {o['name']: _deger(o) for o in r.json().get('data', [])}, None
    son, out = ig.hata(r), {}
    kod = (r.json().get('error', {}) if 'json' in r.headers.get('content-type', '') else {}).get('code')
    if kod in (10, 190, 200) or 'permission' in son.lower():  # izin / anahtar sorunu: tek tek denemenin anlamı yok
        return {}, son
    for m in metrikler:
        r = iste([m])
        if r.status_code == 200:
            out.update({o['name']: _deger(o) for o in r.json().get('data', [])})
        else:
            son = ig.hata(r)
    return out, (None if out else son)


def facebook_durum(token):
    """Yalnızca bilgi: anahtarın gördüğü Facebook sayfası ve oradaki son videolar (otomatik paylaşım çalışıyor mu?)."""
    if 'graph.facebook.com' not in ig.API:
        print('Facebook: bu anahtar Instagram girişiyle alınmış, sayfaya erişemez.')
        return
    sayfalar = []
    for uc in ('me/accounts', 'me/assigned_pages'):
        r = requests.get(f'{ig.API}/{uc}', params={'fields': 'id,name', 'access_token': token}, timeout=30)
        if r.status_code == 200:
            sayfalar += [p for p in r.json().get('data', []) if p['id'] not in [q['id'] for q in sayfalar]]
        else:
            print(f'Facebook {uc}: {ig.hata(r)}')
    print('Facebook sayfaları: ' + (', '.join(p.get('name', '?') for p in sayfalar) or 'yok'))
    for p in sayfalar:
        r = requests.get(f"{ig.API}/{p['id']}/video_reels", params={'fields': 'created_time,description', 'limit': 8, 'access_token': token}, timeout=30)
        if r.status_code != 200:
            print(f"  {p.get('name')}: videolar okunamadı: {ig.hata(r)}")
            continue
        for v in r.json().get('data', []):
            print(f"  {p.get('name')} · {v.get('created_time')} · {(v.get('description') or '')[:60]!r}")


def main():
    token = os.environ.get('IG_TOKEN')
    if not token:
        sys.exit('IG_TOKEN tanımlı değil (GitHub > Settings > Secrets).')
    ig.hesap_bul(token)
    # anahtarın izin adları (değerler değil): eksik izni görmek için
    r = requests.get(f'{ig.API}/me/permissions', params={'access_token': token}, timeout=30)
    if r.status_code == 200:
        print('Anahtarın izinleri: ' + ', '.join(sorted(p['permission'] for p in r.json().get('data', []) if p.get('status') == 'granted')))
    try:
        facebook_durum(token)
    except Exception as e:  # bilgi amaçlı; istatistiği engellemesin
        print(f'Facebook durumu okunamadı: {type(e).__name__}')
    simdi = datetime.now(ig.TZ)
    yay = json.load(open(KAYIT, encoding='utf-8'))
    eski = json.load(open(CIKTI, encoding='utf-8')).get('bolumler', {}) if os.path.exists(CIKTI) else {}
    bolumler, hatalar = {}, []
    for kimlik, k in yay.items():
        b = dict(eski.get(kimlik, {}))
        b['yayin'] = k.get('yayin')
        if k.get('medya'):
            o, h = olcumler(k['medya'], REELS, token)
            if o:
                b['reels'] = o
                b.setdefault('gecmis', {})[simdi.strftime('%Y-%m-%d')] = o.get('views')
            elif h:
                hatalar.append(f'{kimlik}: {h}')
        hk = k.get('hikaye')
        if hk and hk.get('medya'):
            yas = simdi - datetime.strptime(hk['yayin'], '%Y-%m-%d %H:%M').replace(tzinfo=ig.TZ)
            if yas.total_seconds() < SAATLIK * 3600:
                o, _ = olcumler(hk['medya'], HIKAYE, token)
                if o:
                    b['hikaye'] = o
        bolumler[kimlik] = b
    olculen = [x for x in bolumler.values() if x.get('reels')]
    izin_yok = bool(hatalar) and len(hatalar) == len([1 for k in yay.values() if k.get('medya')])
    if izin_yok:  # izlenme izni gelene kadar temel izinle okunabilen beğeni ve yorum sayıları
        print('::warning title=İstatistik::Anahtarda izlenme izni yok (instagram_manage_insights). Meta panelinden bu izinle yeni anahtar '
              'üretilip IG_TOKEN güncellenince izlenmeler de gelir. Şimdilik yalnızca beğeni ve yorum okunuyor. Hata: ' + hatalar[0])
        hatalar = []
        for kimlik, k in yay.items():
            r = requests.get(f"{ig.API}/{k.get('medya')}", params={'fields': 'like_count,comments_count', 'access_token': token}, timeout=30)
            if r.status_code == 200:
                bolumler[kimlik]['temel'] = {'likes': r.json().get('like_count'), 'comments': r.json().get('comments_count')}
        olculen = [x for x in bolumler.values() if x.get('temel')]
    for h in hatalar:
        print('Uyarı: ' + h)
    with open(CIKTI, 'w', encoding='utf-8') as f:
        json.dump({'cekildi': simdi.strftime('%Y-%m-%d %H:%M'), 'izlenme_izni': not izin_yok, 'bolumler': bolumler}, f, ensure_ascii=False, indent=1)
    print(f'\n{len(olculen)} bölüm ölçüldü ({simdi:%d.%m.%Y %H:%M}). Çoktan aza:')
    if izin_yok:
        for kimlik, b in sorted(bolumler.items(), key=lambda q: -((q[1].get('temel') or {}).get('likes') or 0)):
            print(f"{kimlik:24} beğeni {(b.get('temel') or {}).get('likes')}, yorum {(b.get('temel') or {}).get('comments')}")
        return
    print(f"{'bölüm':24}{'izlenme':>9}{'erişim':>8}{'beğeni':>8}{'gönderme':>10}{'kayıt':>7}{'ort. izleme':>13}")
    for kimlik, b in sorted(bolumler.items(), key=lambda q: -((q[1].get('reels') or {}).get('views') or 0)):
        o = b.get('reels') or {}
        ort = (o.get('ig_reels_avg_watch_time') or 0) / 1000
        print(f"{kimlik:24}{o.get('views') or 0:>9}{o.get('reach') or 0:>8}{o.get('likes') or 0:>8}{o.get('shares') or 0:>10}{o.get('saved') or 0:>7}{ort:>10.1f} sn")


if __name__ == '__main__':
    try:
        main()
    except SystemExit as e:
        if isinstance(e.code, str):
            print(f'::error title=İstatistik::{e.code}')
        raise
