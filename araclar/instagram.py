"""Üretilen videoyu Instagram'a Reels olarak yayınlar (Instagram API with Instagram Login).

Akış: video herkese açık adreste hazır mı → paylaşım saatini bekle → konteyner oluştur → işlenmesini bekle → yayınla.
Kullanım: python araclar/instagram.py --bilgi site/il01_adana.json --taban https://kullanici.github.io/hertelden-otomasyon/
          [--kuru] [--hemen]
"""
import argparse, json, os, sys, time
from datetime import datetime
from zoneinfo import ZoneInfo
import requests

SURUM = os.environ.get('IG_API_VERSION', 'v27.0')
API = f'https://graph.instagram.com/{SURUM}'
TZ = ZoneInfo('Europe/Istanbul')
KOK = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))


def hata(r):
    try:
        e = r.json().get('error', {})
        return f"HTTP {r.status_code}: {e.get('message')} (kod {e.get('code')}, alt kod {e.get('error_subcode')})"
    except Exception:
        return f'HTTP {r.status_code}: {r.text[:300]}'


def hesap_bul(token):
    """Anahtar türünü anlar ve API adresini ona göre seçer:
    - Instagram Login anahtarı  → graph.instagram.com
    - Unified Login (Business Integration System User) anahtarı → graph.facebook.com
      (hesap kimliği /me/assigned_instagram_accounts ile bulunur; IG_USER_ID verilirse o kullanılır)"""
    global API
    ig_id = os.environ.get('IG_USER_ID', '').strip()
    hesap = os.environ.get('IG_HESAP', 'hertelden.60snbilgi').lstrip('@').lower()
    hostlar = [os.environ['IG_API_HOST']] if os.environ.get('IG_API_HOST') else ['graph.facebook.com', 'graph.instagram.com']
    son = []
    for host in hostlar:
        taban = f'https://{host}/{SURUM}'
        if host == 'graph.instagram.com':
            r = requests.get(f'{taban}/me', params={'fields': 'user_id,username', 'access_token': token}, timeout=30)
            if r.status_code == 200:
                API = taban
                kim = ig_id or r.json().get('user_id') or 'me'
                print(f"Instagram hesabı: @{r.json().get('username')} (kimlik {kim}, {host})")
                return kim
        else:
            if ig_id:
                r = requests.get(f'{taban}/{ig_id}', params={'fields': 'username', 'access_token': token}, timeout=30)
                if r.status_code == 200:
                    API = taban
                    print(f"Instagram hesabı: @{r.json().get('username')} (kimlik {ig_id}, {host})")
                    return ig_id
            else:
                r = requests.get(f'{taban}/me/assigned_instagram_accounts', params={'fields': 'id,username', 'access_token': token},
                                 timeout=30)
                if r.status_code == 200:
                    hesaplar = r.json().get('data', [])
                    if hesaplar:
                        sec = next((h for h in hesaplar if str(h.get('username', '')).lower() == hesap), hesaplar[0])
                        API = taban
                        print(f"Instagram hesabı: @{sec.get('username')} (kimlik {sec['id']}, {host}; "
                              f"anahtarda {len(hesaplar)} hesap var)")
                        return sec['id']
                    son.append(f'{host}: anahtara bağlı Instagram hesabı yok')
                    continue
        son.append(f'{host}: ' + hata(r))
    sys.exit('Instagram anahtarı çalışmıyor. ' + ' | '.join(son))


def adres_hazir_mi(url, sure=420):
    bitis = time.time() + sure
    while time.time() < bitis:
        try:
            r = requests.head(url, timeout=20, allow_redirects=True)
            if r.status_code == 200:
                print(f'Video yayında: {url}')
                return
        except requests.RequestException:
            pass
        time.sleep(15)
    raise RuntimeError(f'Video adresi açılmadı: {url}')


def saati_bekle(zaman, en_fazla=60 * 60):
    hedef = datetime.strptime(zaman, '%Y-%m-%d %H:%M').replace(tzinfo=TZ)
    kalan = (hedef - datetime.now(TZ)).total_seconds()
    if kalan > 0:
        kalan = min(kalan, en_fazla)
        print(f'Paylaşım saatine {int(kalan)} sn var, bekleniyor…')
        time.sleep(kalan)


def yayinla(video_url, aciklama, token, kim='me', tur='REELS'):
    veri = {'media_type': tur, 'video_url': video_url, 'access_token': token}
    if tur == 'REELS':
        veri.update({'caption': aciklama, 'share_to_feed': 'true'})
    r = requests.post(f'{API}/{kim}/media', data=veri, timeout=60)
    if r.status_code != 200:
        raise RuntimeError('Konteyner oluşturulamadı: ' + hata(r))
    kap = r.json()['id']
    print(f'Konteyner: {kap}')
    bitis = time.time() + 15 * 60
    durum = ''
    while time.time() < bitis:
        time.sleep(20)
        r = requests.get(f'{API}/{kap}', params={'fields': 'status_code,status', 'access_token': token}, timeout=30)
        if r.status_code != 200:
            print('Durum okunamadı: ' + hata(r))
            continue
        durum = r.json().get('status_code', '')
        print(f'Durum: {durum}')
        if durum == 'FINISHED':
            break
        if durum in ('ERROR', 'EXPIRED'):
            raise RuntimeError(f"Instagram videoyu işleyemedi: {r.json().get('status')}")
    if durum != 'FINISHED':
        raise RuntimeError('Video 15 dakikada işlenmedi.')
    r = requests.post(f'{API}/{kim}/media_publish', data={'creation_id': kap, 'access_token': token}, timeout=60)
    if r.status_code != 200:
        raise RuntimeError('Yayınlanamadı: ' + hata(r))
    return r.json()['id']


def yorum_yaz(medya, metin, token):
    if not metin:
        return
    r = requests.post(f'{API}/{medya}/comments', data={'message': metin, 'access_token': token}, timeout=30)
    print('İlk yorum yazıldı.' if r.status_code == 200 else 'İlk yorum yazılamadı (izin yoksa normal): ' + hata(r))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--bilgi', required=True)
    ap.add_argument('--taban', required=True, help='GitHub Pages adresi')
    ap.add_argument('--kayit', default=os.path.join(KOK, 'yayinlananlar.json'))
    ap.add_argument('--kuru', action='store_true', help='Her şeyi yap ama Instagram’a gönderme')
    ap.add_argument('--hemen', action='store_true', help='Paylaşım saatini bekleme')
    ap.add_argument('--saat', default='', help='Paylaşım saati "YYYY-AA-GG SS:DD" (boş = bölümün kendi zamanı)')
    ap.add_argument('--sadece-hikaye', action='store_true', help='Reels paylaşma, sadece hikaye at')
    a = ap.parse_args()
    b = json.load(open(a.bilgi, encoding='utf-8'))
    url = a.taban.rstrip('/') + '/' + b['video']
    adres_hazir_mi(url)
    token = os.environ.get('IG_TOKEN')
    kim = hesap_bul(token) if token else None
    if a.kuru:
        print('KURU ÇALIŞMA — Instagram’a gönderilmedi.\n--- Açıklama ---\n' + b['aciklama'])
        return
    if not token:
        sys.exit('IG_TOKEN tanımlı değil (GitHub > Settings > Secrets).')
    kayit = json.load(open(a.kayit, encoding='utf-8')) if os.path.exists(a.kayit) else {}
    simdi = lambda: datetime.now(TZ).strftime('%Y-%m-%d %H:%M')

    def kaydet():
        with open(a.kayit, 'w', encoding='utf-8') as f:
            json.dump(kayit, f, ensure_ascii=False, indent=2)

    onceki = kayit.get(b['kimlik'], {})
    yeniden = os.environ.get('YENIDEN') == '1'
    if not a.sadece_hikaye and onceki.get('medya') and not yeniden:
        print(f"DURDURULDU: {b['kimlik']} zaten Reels olarak paylaşılmış ({onceki.get('yayin')}). Tekrar paylaşılmaz.")
        return
    if not a.sadece_hikaye:
        if not a.hemen:
            saati_bekle(a.saat or b['zaman'])
        medya = yayinla(url, b['aciklama'], token, kim)
        print(f'Yayınlandı! Medya kimliği: {medya}')
        kayit[b['kimlik']] = {'medya': medya, 'yayin': simdi()}
        kaydet()
        if os.environ.get('ILK_YORUM', '1') == '1':
            yorum_yaz(medya, b.get('ilk_yorum', ''), token)
    if (a.sadece_hikaye or os.environ.get('HIKAYE', '1') == '1') and onceki.get('hikaye') and not yeniden:
        print(f"Hikaye zaten paylaşılmış ({onceki['hikaye'].get('yayin')}), tekrar atılmadı.")
    elif a.sadece_hikaye or os.environ.get('HIKAYE', '1') == '1':
        try:
            hk = yayinla(url, '', token, kim, tur='STORIES')
            print(f'Hikaye paylaşıldı: {hk}')
            kayit.setdefault(b['kimlik'], {})['hikaye'] = {'medya': hk, 'yayin': simdi()}
            kaydet()
        except Exception as e:  # hikaye olmasa da Reels yayında kalır
            print(f'Hikaye paylaşılamadı: {e}')
            if a.sadece_hikaye:
                raise


if __name__ == '__main__':
    try:
        main()
    except SystemExit as e:
        if isinstance(e.code, str):
            print(f'::error title=Instagram::{e.code}')  # GitHub arayüzünde görünsün
        raise
    except Exception as e:
        print(f'::error title=Instagram::{type(e).__name__}: {e}'.replace('\n', ' '))
        raise
