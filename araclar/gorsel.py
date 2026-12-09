"""Wikimedia Commons'tan serbest lisanslı fotoğraf indirir (önbellekli) ve aday arar.

Bölüm dosyası fotoğrafı Commons dosya adıyla ister: Foto('File:Düden waterfalls.jpg').
İndirilen her fotoğrafın yanında yazar ve lisans bilgisi saklanır; bunlar Instagram açıklamasına
"Görseller" satırı olarak eklenir (CC BY / CC BY-SA bunu şart koşar).

Kullanım (aday arama, GitHub Actions'ta çalışır; Claude'un sanal makinesi Commons'a erişemez):
  python araclar/gorsel.py ara cikti_klasoru "Düden waterfalls" "Aspendos theatre" ...
  → her sorgu için en iyi 12 adayın küçük resimleri ve isimli bir temas sayfası (jpg)
"""
import hashlib, html, io, json, os, re, sys, time
import requests
from PIL import Image, ImageDraw, ImageFont, ImageOps

KOK = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
ONBELLEK = os.path.join(KOK, 'onbellek', 'gorsel')
API = 'https://commons.wikimedia.org/w/api.php'
UA = {'User-Agent': 'hertelden-otomasyon/2.0 (https://github.com/akifs38/hertelden-otomasyon; Instagram egitim videolari)'}
IZINLI = re.compile(r'(CC0|Public domain|PD|CC BY(-SA)? [0-9.]+|CC BY(-SA)?$|Attribution|FAL)', re.I)
YASAK = re.compile(r'(NC|ND|fair use|non-free)', re.I)
UZUN_KENAR = 2400  # indirilen fotoğraf en fazla bu yüksekliğe/genişliğe küçültülür


def _anahtar(baslik):
    return hashlib.sha1(baslik.strip().encode('utf-8')).hexdigest()[:16]


def _temiz(h):
    t = html.unescape(re.sub(r'<[^>]+>', '', h or '')).strip()
    return re.sub(r'\s+', ' ', t)


def _get(params, deneme=4):
    params = {'format': 'json', 'formatversion': '2', **params}
    for k in range(deneme):
        try:
            r = requests.get(API, params=params, headers=UA, timeout=40)
            if r.status_code == 200:
                return r.json()
        except requests.RequestException:
            pass
        time.sleep(3 * (k + 1))
    raise RuntimeError(f'Commons API yanıt vermedi: {params.get("titles") or params.get("gsrsearch")}')


def _bilgi(sayfa):
    ii = (sayfa.get('imageinfo') or [{}])[0]
    em = ii.get('extmetadata', {})
    v = lambda k: _temiz(em.get(k, {}).get('value', ''))
    return {'baslik': sayfa.get('title'), 'url': ii.get('url'), 'thumb': ii.get('thumburl'),
            'en': ii.get('width'), 'boy': ii.get('height'), 'mime': ii.get('mime'),
            'yazar': v('Artist')[:80] or 'bilinmiyor', 'lisans': v('LicenseShortName') or '?',
            'lisans_url': v('LicenseUrl'), 'aciklama': v('ImageDescription')[:200],
            'sayfa': ii.get('descriptionurl')}


def lisans_uygun(b):
    return bool(IZINLI.search(b['lisans'])) and not YASAK.search(b['lisans'])


def indir(baslik, sadece_onbellek=False):
    """Commons dosyasını indirir ve önbelleğe koyar. (jpg yolu, bilgi sözlüğü) döner."""
    if not baslik.startswith('File:'):
        baslik = 'File:' + baslik
    k = _anahtar(baslik)
    jpg, js = os.path.join(ONBELLEK, k + '.jpg'), os.path.join(ONBELLEK, k + '.json')
    if os.path.exists(jpg) and os.path.exists(js):
        return jpg, json.load(open(js, encoding='utf-8'))
    if sadece_onbellek:
        raise RuntimeError(f'Önbellekte yok (çevrimdışı): {baslik}')
    d = _get({'action': 'query', 'titles': baslik, 'prop': 'imageinfo',
              'iiprop': 'url|size|mime|extmetadata', 'iiurlwidth': 3840})
    sayfa = d['query']['pages'][0]
    if sayfa.get('missing') or not sayfa.get('imageinfo'):
        raise RuntimeError(f'Commons’ta yok: {baslik}')
    b = _bilgi(sayfa)
    if not lisans_uygun(b):
        raise RuntimeError(f'Lisans uygun değil ({b["lisans"]}): {baslik}')
    url = b['thumb'] if (b['en'] or 0) > 3840 and b['thumb'] else b['url']
    for k_ in range(4):
        r = requests.get(url, headers=UA, timeout=120)
        if r.status_code == 200:
            break
        time.sleep(5 * (k_ + 1))
    r.raise_for_status()
    im = ImageOps.exif_transpose(Image.open(io.BytesIO(r.content))).convert('RGB')
    s = UZUN_KENAR / max(im.size)
    if s < 1:
        im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    os.makedirs(ONBELLEK, exist_ok=True)
    im.save(jpg, quality=90)
    b['yerel_boyut'] = im.size
    json.dump(b, open(js, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    time.sleep(0.5)  # Commons'a nazik davran
    return jpg, b


def ara(sorgu, n=12):
    """Commons'ta dosya arar; lisansı uygun, yeterince büyük fotoğrafları döndürür."""
    d = _get({'action': 'query', 'generator': 'search', 'gsrsearch': f'{sorgu} filetype:bitmap',
              'gsrnamespace': 6, 'gsrlimit': 40, 'prop': 'imageinfo',
              'iiprop': 'url|size|mime|extmetadata', 'iiurlwidth': 500})
    sonuc = []
    for p in sorted(d.get('query', {}).get('pages', []), key=lambda p: p.get('index', 0)):
        b = _bilgi(p)
        if b['mime'] not in ('image/jpeg', 'image/png') or min(b['en'] or 0, b['boy'] or 0) < 1200:
            continue
        if lisans_uygun(b):
            sonuc.append(b)
        if len(sonuc) >= n:
            break
    return sonuc


def kunye(bilgiler):
    """Instagram açıklaması için kısa görsel künyesi."""
    gorulen, parcalar = set(), []
    for b in bilgiler:
        yazar = re.sub(r'\s*\((talk|Uploads|discuss|contribs)\)', '', b['yazar'], flags=re.I).replace('_', ' ').strip()[:40]
        anahtar = (yazar, b['lisans'])
        if anahtar in gorulen:
            continue
        gorulen.add(anahtar)
        parcalar.append(f"{yazar} ({b['lisans']})")
    return '📷 Görseller: Wikimedia Commons — ' + '; '.join(parcalar) if parcalar else ''


def _temas(adaylar, baslik, yol):
    """Aday küçük resimlerinden numaralı bir temas sayfası çizer."""
    fd = os.path.join(KOK, 'fonts')
    f = ImageFont.truetype(os.path.join(fd, 'Poppins-Medium.ttf'), 18)
    fb = ImageFont.truetype(os.path.join(fd, 'Poppins-Bold.ttf'), 30)
    hw, hh, sut = 400, 300, 4
    satir = (len(adaylar) + sut - 1) // sut
    im = Image.new('RGB', (hw * sut, 60 + satir * (hh + 64)), (20, 20, 24))
    d = ImageDraw.Draw(im)
    d.text((16, 12), baslik, font=fb, fill=(255, 210, 80))
    for i, b in enumerate(adaylar):
        x, y = (i % sut) * hw, 60 + (i // sut) * (hh + 64)
        try:
            r = requests.get(b['thumb'], headers=UA, timeout=40)
            t = Image.open(io.BytesIO(r.content)).convert('RGB')
            t.thumbnail((hw - 8, hh - 8))
            im.paste(t, (x + (hw - t.width) // 2, y + (hh - t.height) // 2))
        except Exception:
            d.rectangle((x + 4, y + 4, x + hw - 4, y + hh - 4), outline=(120, 40, 40), width=3)
        d.text((x + 8, y + hh + 2), f"{i + 1}. {b['en']}x{b['boy']} {b['lisans']}"[:40], font=f, fill=(255, 255, 255))
        d.text((x + 8, y + hh + 26), b['baslik'][5:45], font=f, fill=(180, 180, 190))
        time.sleep(0.2)
    im.save(yol, quality=85)


if __name__ == '__main__':
    if len(sys.argv) >= 4 and sys.argv[1] == 'ara':
        klasor = sys.argv[2]
        os.makedirs(klasor, exist_ok=True)
        hepsi = {}
        for i, q in enumerate(sys.argv[3:]):
            ad = ara(q)
            hepsi[q] = [{k: b[k] for k in ('baslik', 'en', 'boy', 'lisans', 'yazar', 'aciklama')} for b in ad]
            _temas(ad, q, os.path.join(klasor, f'aday_{i:02d}.jpg'))
            print(f'{q}: {len(ad)} aday')
        json.dump(hepsi, open(os.path.join(klasor, 'adaylar.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    elif len(sys.argv) >= 3 and sys.argv[1] == 'indir':
        for t in sys.argv[2:]:
            print(indir(t))
    else:
        print(__doc__)
