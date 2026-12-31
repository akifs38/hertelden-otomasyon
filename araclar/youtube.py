"""Instagram'da paylaşılan videoyu YouTube'a (Shorts) yükler.

Instagram paylaşımı bitince çalışır (.github/workflows/youtube.yml). Hangi videoların yüklendiği veri/youtube.json'da tutulur;
aynı video iki kez yüklenmez. BASLANGIC'tan önce paylaşılan eski videolar yüklenmez.
Sırlar: YT_CLIENT_ID, YT_CLIENT_SECRET, YT_REFRESH_TOKEN (README > YouTube). Eksikse hiçbir şey yapmadan biter.
KURU=1: yalnızca anahtarı ve kanalı kontrol eder, yüklemez.
"""
import json, os, subprocess, sys, tempfile
from datetime import datetime
from ortak import KOK, TZ, gh, yayinlananlar
import requests

BASLANGIC = os.environ.get('YT_BASLANGIC') or '2026-12-22 16:00'
KAYIT = os.path.join(KOK, 'veri', 'youtube.json')
API = 'https://www.googleapis.com/youtube/v3'
YUKLE = 'https://www.googleapis.com/upload/youtube/v3/videos'


def hata(r):
    try:
        e = r.json().get('error', {})
        if isinstance(e, str):  # OAuth uçları
            return f"HTTP {r.status_code}: {e} – {r.json().get('error_description', '')}"
        return f"HTTP {r.status_code}: {e.get('message')} ({', '.join(q.get('reason', '') for q in e.get('errors', []))})"
    except Exception:
        return f'HTTP {r.status_code}'


def erisim():
    r = requests.post('https://oauth2.googleapis.com/token', data={
        'client_id': os.environ['YT_CLIENT_ID'], 'client_secret': os.environ['YT_CLIENT_SECRET'],
        'refresh_token': os.environ['YT_REFRESH_TOKEN'], 'grant_type': 'refresh_token'}, timeout=30)
    if r.status_code != 200:
        sys.exit('YouTube anahtarı çalışmıyor: ' + hata(r) + '. "invalid_grant" ise yenileme anahtarının süresi dolmuş ya da iptal edilmiştir; '
                 'OAuth Playground’dan yenisini al.')
    j = r.json()['access_token']
    print(f'::add-mask::{j}')
    omur = r.json().get('refresh_token_expires_in')  # yalnızca süreli (test modu) anahtarlarda gelir
    if omur:
        print(f'::warning title=YouTube::Yenileme anahtarı süreli: {omur / 86400:.1f} gün sonra ölecek. Google’da uygulama "In production" iken '
              'OAuth Playground’dan yeni anahtar alıp YT_REFRESH_TOKEN sırrını güncelle.')
    else:
        print('Yenileme anahtarı süresiz görünüyor.')
    return {'Authorization': f'Bearer {j}'}


def kanal(bas):
    r = requests.get(f'{API}/channels', params={'part': 'snippet,status', 'mine': 'true'}, headers=bas, timeout=30)
    if r.status_code != 200:
        sys.exit('YouTube kanalı okunamadı: ' + hata(r))
    k = r.json().get('items', [])
    if not k:
        sys.exit('Bu Google hesabında YouTube kanalı yok. Önce youtube.com’da kanal oluştur.')
    print(f"YouTube kanalı: {k[0]['snippet']['title']} ({k[0]['snippet'].get('customUrl', '')})")


def ust_veri(kimlik, b):
    baslik = b.get('baslik') or kimlik
    if kimlik.startswith('hik'):
        baslik += ' | Hüzünlü animasyon hikâye'
    metin = b['aciklama'].replace('Takip et: @hertelden.60snbilgi', 'Abone ol! Instagram: @hertelden.60snbilgi') \
        .replace('takip et: @hertelden.60snbilgi', 'abone ol! Instagram: @hertelden.60snbilgi') \
        .replace('yarın 18:00’de', 'çok yakında')  # YouTube'a yükleme günü farklı olabilir
    temiz = lambda s: s.replace('<', '').replace('>', '')
    etiket = [w[1:] for w in metin.split() if w.startswith('#')]
    return {'snippet': {'title': temiz(baslik)[:91] + ' #shorts', 'description': temiz(metin)[:4900], 'tags': etiket[:10],
                        'categoryId': '24' if kimlik.startswith(('hik', 'efs')) else '27', 'defaultLanguage': 'tr', 'defaultAudioLanguage': 'tr'},
            'status': {'privacyStatus': 'public', 'selfDeclaredMadeForKids': False, 'embeddable': True}}


def yukle(kimlik, bas):
    with tempfile.TemporaryDirectory() as d:
        r = gh('release', 'download', f'onizleme-{kimlik}', '-D', d, '-p', f'{kimlik}.mp4', '-p', f'{kimlik}.json', check=False)
        mp4, bilgi = os.path.join(d, f'{kimlik}.mp4'), os.path.join(d, f'{kimlik}.json')
        if r.returncode != 0 or not (os.path.exists(mp4) and os.path.exists(bilgi)):
            raise RuntimeError(f'{kimlik}: video Release’te bulunamadı')
        v = ust_veri(kimlik, json.load(open(bilgi, encoding='utf-8')))
        boy = os.path.getsize(mp4)
        r = requests.post(YUKLE, params={'uploadType': 'resumable', 'part': 'snippet,status'}, json=v, timeout=60,
                          headers={**bas, 'X-Upload-Content-Type': 'video/mp4', 'X-Upload-Content-Length': str(boy)})
        if r.status_code != 200:
            raise RuntimeError('Yükleme başlatılamadı: ' + hata(r))
        with open(mp4, 'rb') as f:
            r = requests.put(r.headers['Location'], data=f, headers={**bas, 'Content-Type': 'video/mp4'}, timeout=900)
        if r.status_code not in (200, 201):
            raise RuntimeError('Yükleme tamamlanamadı: ' + hata(r))
        return r.json()


def uzun_istegi():
    """komut/youtube.txt "uzun <kimlik> [not]" ise ve bu çalışma o dosyanın push'undan geldiyse kimliği döner."""
    yol = os.path.join(KOK, 'komut', 'youtube.txt')
    if os.environ.get('GITHUB_EVENT_NAME') != 'push' or not os.path.exists(yol):
        return None
    p = open(yol, encoding='utf-8').read().split()
    return p[1] if len(p) > 1 and p[0] == 'uzun' else None


def uzun_yukle(kimlik, bas):
    """Yatay uzun video: Release'teki mp4 + kapak (.jpg) + bilgi (.json). Dönen: YouTube yanıtı"""
    with tempfile.TemporaryDirectory() as d:
        gh('release', 'download', f'onizleme-{kimlik}', '-D', d, check=False)
        mp4, bilgi, kapak = (os.path.join(d, kimlik + u) for u in ('.mp4', '.json', '.jpg'))
        if not (os.path.exists(mp4) and os.path.exists(bilgi)):
            raise RuntimeError(f'{kimlik}: video Release’te bulunamadı')
        b = json.load(open(bilgi, encoding='utf-8'))
        y = b.get('youtube', {})
        temiz = lambda s: s.replace('<', '').replace('>', '')
        v = {'snippet': {'title': temiz(b['baslik'])[:100], 'description': temiz(b['aciklama'])[:4900], 'tags': y.get('etiketler', [])[:15],
                         'categoryId': y.get('kategori', '27'), 'defaultLanguage': 'tr', 'defaultAudioLanguage': 'tr'},
             'status': {'privacyStatus': 'public', 'selfDeclaredMadeForKids': False, 'embeddable': True}}
        r = requests.post(YUKLE, params={'uploadType': 'resumable', 'part': 'snippet,status'}, json=v, timeout=60,
                          headers={**bas, 'X-Upload-Content-Type': 'video/mp4', 'X-Upload-Content-Length': str(os.path.getsize(mp4))})
        if r.status_code != 200:
            raise RuntimeError('Yükleme başlatılamadı: ' + hata(r))
        with open(mp4, 'rb') as f:
            r = requests.put(r.headers['Location'], data=f, headers={**bas, 'Content-Type': 'video/mp4'}, timeout=1500)
        if r.status_code not in (200, 201):
            raise RuntimeError('Yükleme tamamlanamadı: ' + hata(r))
        yanit = r.json()
        if os.path.exists(kapak):
            with open(kapak, 'rb') as f:
                r = requests.post('https://www.googleapis.com/upload/youtube/v3/thumbnails/set', params={'videoId': yanit['id']}, data=f,
                                  headers={**bas, 'Content-Type': 'image/jpeg'}, timeout=120)
            print('Kapak yüklendi.' if r.status_code == 200 else '::warning title=YouTube::Kapak yüklenemedi: ' + hata(r))
        return yanit


def main():
    eksik = [k for k in ('YT_CLIENT_ID', 'YT_CLIENT_SECRET', 'YT_REFRESH_TOKEN') if not os.environ.get(k)]
    if eksik:
        print(f'::notice title=YouTube::Henüz kurulmadı, eksik sırlar: {", ".join(eksik)}. Hiçbir şey yüklenmedi.')
        return
    bas = erisim()
    kanal(bas)
    kayit = json.load(open(KAYIT, encoding='utf-8')) if os.path.exists(KAYIT) else {}
    uzun = uzun_istegi()
    if uzun:
        if uzun in kayit:
            print(f'{uzun} zaten yüklü: {kayit[uzun]}')
            return
        if os.environ.get('KURU') == '1':
            print(f'KURU ÇALIŞMA: {uzun} yüklenmedi.')
            return
        y = uzun_yukle(uzun, bas)
        durum = y.get('status', {}).get('privacyStatus')
        print(f"::notice title=YouTube::Uzun video yüklendi: https://youtu.be/{y['id']} ({durum})")
        kayit[uzun] = {'video': y['id'], 'yayin': datetime.now(TZ).strftime('%Y-%m-%d %H:%M'), 'durum': durum, 'uzun': True}
        with open(KAYIT, 'w', encoding='utf-8') as f:
            json.dump(kayit, f, ensure_ascii=False, indent=2)
        return
    sira = sorted((v['yayin'], k) for k, v in yayinlananlar().items() if v.get('medya') and v.get('yayin', '') >= BASLANGIC and k not in kayit)
    print('Yüklenecek: ' + (', '.join(k for _, k in sira) or 'yok'))
    if os.environ.get('KURU') == '1':
        print('KURU ÇALIŞMA: YouTube’a hiçbir şey yüklenmedi.')
        return
    for _, kimlik in sira[:3]:
        y = yukle(kimlik, bas)
        durum = y.get('status', {}).get('privacyStatus')
        print(f"Yüklendi: https://youtube.com/shorts/{y['id']} ({durum})")
        if durum != 'public':
            print(f'::warning title=YouTube::{kimlik} "{durum}" olarak yüklendi; YouTube Studio’dan herkese açık yap.')
        kayit[kimlik] = {'video': y['id'], 'yayin': datetime.now(TZ).strftime('%Y-%m-%d %H:%M'), 'durum': durum}
        with open(KAYIT, 'w', encoding='utf-8') as f:
            json.dump(kayit, f, ensure_ascii=False, indent=2)


if __name__ == '__main__':
    try:
        main()
    except SystemExit as e:
        if isinstance(e.code, str):
            print(f'::error title=YouTube::{e.code}')
        raise
    except Exception as e:
        print(f'::error title=YouTube::{type(e).__name__}: {e}'.replace('\n', ' '))
        raise
