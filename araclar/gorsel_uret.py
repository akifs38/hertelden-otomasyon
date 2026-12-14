"""Gemini (Nano Banana) ile görsel üretir.

Kullanım: python araclar/gorsel_uret.py gorsel_uret/istek.json <cikti_klasoru>

istek.json:
{
  "etiket": "astronot-kirmizi",
  "istem": "…",
  "oranlar": ["16:9", "9:16"],
  "boyut": "4K"
}
Anahtar GEMINI_API_KEY ortam değişkeninden okunur (GitHub Secrets). Asla yazdırılmaz.
"""
import base64, json, os, sys, time, urllib.request, urllib.error
from PIL import Image

API = 'https://generativelanguage.googleapis.com/v1beta/models/{}:generateContent'
MODELLER = [
    'gemini-3-pro-image-preview',
    'gemini-3-pro-image',
    'gemini-3.1-flash-image',
    'gemini-3.1-flash-image-preview',
    'gemini-nano-banana-2.1',
    'gemini-2.5-flash-image',
]
BOYUT_YOK = {'gemini-2.5-flash-image'}  # bu model yalnızca 1K üretir


def hata(baslik, mesaj):
    mesaj = ' '.join(str(mesaj).split())[:400]
    print(f'::error title={baslik}::{mesaj}', flush=True)


def iste(model, istem, oran, boyut, anahtar):
    ayar = {'aspectRatio': oran}
    if model not in BOYUT_YOK:
        ayar['imageSize'] = boyut
    govde = {
        'contents': [{'parts': [{'text': istem}]}],
        'generationConfig': {'responseModalities': ['TEXT', 'IMAGE'], 'imageConfig': ayar},
    }
    istek = urllib.request.Request(
        API.format(model), data=json.dumps(govde).encode(),
        headers={'x-goog-api-key': anahtar, 'Content-Type': 'application/json'})
    with urllib.request.urlopen(istek, timeout=300) as y:
        cevap = json.load(y)
    for aday in cevap.get('candidates', []):
        for parca in aday.get('content', {}).get('parts', []):
            veri = parca.get('inlineData') or parca.get('inline_data')
            if veri and veri.get('data'):
                return base64.b64decode(veri['data']), veri.get('mimeType') or veri.get('mime_type', 'image/png')
    neden = cevap.get('promptFeedback') or [a.get('finishReason') for a in cevap.get('candidates', [])]
    raise RuntimeError(f'görsel dönmedi: {neden}')


def main():
    istek = json.load(open(sys.argv[1], encoding='utf-8'))
    cikti = sys.argv[2]
    os.makedirs(cikti, exist_ok=True)
    anahtar = os.environ.get('GEMINI_API_KEY', '')
    if not anahtar:
        hata('Görsel', 'GEMINI_API_KEY tanımlı değil')
        sys.exit(1)
    etiket, istem = istek['etiket'], istek['istem']
    boyut = istek.get('boyut', '4K')
    notlar = [f'**İstem:** {istem}', '']
    basari = 0
    for oran in istek.get('oranlar', ['16:9']):
        for model in MODELLER:
            try:
                t = time.time()
                veri, tur = iste(model, istem, oran, boyut, anahtar)
            except urllib.error.HTTPError as e:
                govde = e.read().decode('utf-8', 'replace')
                try:
                    govde = json.loads(govde)['error']['message']
                except Exception:
                    pass
                hata('Görsel', f'{model} {oran}: HTTP {e.code} {govde}')
                continue
            except Exception as e:
                hata('Görsel', f'{model} {oran}: {e}')
                continue
            uzanti = 'jpg' if 'jpeg' in tur else 'png'
            ad = f'{etiket}_{oran.replace(":", "x")}.{uzanti}'
            yol = os.path.join(cikti, ad)
            open(yol, 'wb').write(veri)
            g, y = Image.open(yol).size
            satir = f'{ad}: {g}×{y} px, model {model}, {time.time() - t:.0f} sn'
            print(satir, flush=True)
            notlar.append('- ' + satir)
            basari += 1
            break
    open(os.path.join(cikti, 'notlar.md'), 'w', encoding='utf-8').write('\n'.join(notlar) + '\n')
    if not basari:
        hata('Görsel', 'Hiçbir modelden görsel alınamadı')
        sys.exit(1)


if __name__ == '__main__':
    main()
