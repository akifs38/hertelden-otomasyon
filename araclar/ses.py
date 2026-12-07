"""Seslendirme: Gemini TTS (veya test için sahte ses). Üretilen ses onbellek/ses altında saklanır,
böylece önizleme ile yayın aynı sesi kullanır ve API iki kez çağrılmaz."""
import base64, hashlib, json, os, re, subprocess, time
import numpy as np
import requests

KOK = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
ONBELLEK = os.path.join(KOK, 'onbellek', 'ses')
SR = 44100
MODELLER = [m.strip() for m in os.environ.get('TTS_MODEL', 'gemini-3.1-flash-tts-preview,gemini-2.5-flash-preview-tts').split(',') if m.strip()]
API = 'https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent'


def _anahtar(metin, ses, stil):
    return hashlib.sha1(f'{ses}|{stil}|{metin}'.encode('utf-8')).hexdigest()[:16]


def _flac_oku(yol):
    raw = subprocess.run(['ffmpeg', '-loglevel', 'error', '-i', yol, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'],
                         check=True, capture_output=True).stdout
    return np.frombuffer(raw, dtype=np.float32).astype(float)


def _flac_yaz(yol, x):
    os.makedirs(os.path.dirname(yol), exist_ok=True)
    # Gemini sesi 24 kHz / 16 bit geliyor; önbelleği o çözünürlükte tutmak depo boyutunu küçültür.
    p = subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-',
                        '-ar', '24000', '-sample_fmt', 's16', '-c:a', 'flac', yol],
                       input=x.astype(np.float32).tobytes(), check=True)
    return p


def _hizlandir(x, hiz):
    """Perdeyi bozmadan konuşmayı hızlandırır/yavaşlatır (ör. 1.1 = %10 hızlı)."""
    if abs(hiz - 1.0) < 1e-3:
        return x
    raw = subprocess.run(['ffmpeg', '-loglevel', 'error', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-',
                          '-af', f'atempo={hiz}', '-f', 'f32le', '-'],
                         input=x.astype(np.float32).tobytes(), check=True, capture_output=True).stdout
    return np.frombuffer(raw, dtype=np.float32).astype(float)


def _yeniden_ornekle(x, sr):
    if sr == SR:
        return x
    n = int(len(x) * SR / sr)
    return np.interp(np.linspace(0, len(x) - 1, n), np.arange(len(x)), x)


def _kirp(x, esik=0.02, pay=0.04):
    if len(x) == 0:
        return x
    a = np.abs(x)
    win = int(0.01 * SR)
    env = np.convolve(a, np.ones(win) / win, 'same')
    m = env.max() or 1.0
    idx = np.where(env > m * esik)[0]
    if len(idx) == 0:
        return x
    i0 = max(0, idx[0] - int(pay * SR))
    i1 = min(len(x), idx[-1] + int(pay * SR))
    return x[i0:i1]


def _sahte(metin):
    """Gerçek API olmadan boru hattını denemek için: hece ritminde gürültü."""
    rng = np.random.default_rng(len(metin))
    sure = max(0.6, len(metin) * 0.058)
    n = int(sure * SR)
    t = np.arange(n) / SR
    env = (0.5 + 0.5 * np.sin(2 * np.pi * 4.2 * t)) ** 2
    for m in re.finditer(r'[.,!?;:]', metin):
        c = int(m.start() / max(1, len(metin)) * n)
        env[c:c + int(0.25 * SR)] *= 0.02
    sig = rng.normal(0, 1, n)
    sig = np.convolve(sig, np.ones(8) / 8, 'same') * env * 0.3
    return sig


def _gemini(metin, ses, stil, anahtar):
    istem = f'{stil}\n\n{metin}' if stil else metin
    govde = {'contents': [{'parts': [{'text': istem}]}],
             'generationConfig': {'responseModalities': ['AUDIO'],
                                  'speechConfig': {'voiceConfig': {'prebuiltVoiceConfig': {'voiceName': ses}}}}}
    son_hata = None
    for model in MODELLER:
        for deneme in range(6):
            r = requests.post(API.format(model=model), headers={'x-goog-api-key': anahtar}, json=govde, timeout=180)
            if r.status_code == 200 and 'inlineData' not in r.text:
                son_hata = f'{model}: ses dönmedi'
                time.sleep(5)
                continue
            if r.status_code == 200:
                parca = r.json()['candidates'][0]['content']['parts'][0]['inlineData']
                mime = parca.get('mimeType', '')
                m = re.search(r'rate=(\d+)', mime)
                sr = int(m.group(1)) if m else 24000
                pcm = np.frombuffer(base64.b64decode(parca['data']), dtype='<i2').astype(float) / 32768.0
                return _yeniden_ornekle(pcm, sr)
            son_hata = f'{model}: HTTP {r.status_code} {r.text[:300]}'
            if r.status_code in (404, 400, 403):
                break
            m = re.search(r'"retryDelay":\s*"(\d+)', r.text)
            bekle = int(m.group(1)) + 2 if m else 10 * (deneme + 1)
            if bekle > 120:  # günlük kota dolmuş: diğer modeli dene
                break
            print(f'{model}: HTTP {r.status_code}, {bekle} sn sonra tekrar…')
            time.sleep(bekle)
    print(f'::error title=Seslendirme::' + str(son_hata).replace(chr(10), ' ')[:600])  # GitHub arayüzünde görünür
    raise RuntimeError(f'Seslendirme başarısız: {son_hata}')


def sentezle(metin, ses='Kore', stil='', sahte=False):
    """Bir satırı seslendirir; 44.1 kHz mono float dizi döndürür (baştaki/sondaki sessizlik kırpılmış)."""
    hiz = float(os.environ.get('TTS_HIZ', '1.0') or 1.0)
    anahtar_ = _anahtar(metin, ses, stil)
    yol = os.path.join(ONBELLEK, f'{anahtar_}.flac')
    if sahte:
        return _hizlandir(_kirp(_sahte(metin)), hiz)
    if os.path.exists(yol):
        return _hizlandir(_flac_oku(yol), hiz)
    api = os.environ.get('GEMINI_API_KEY')
    if not api:
        raise RuntimeError('GEMINI_API_KEY tanımlı değil (GitHub > Settings > Secrets).')
    x = _kirp(_gemini(metin, ses, stil, api))
    _flac_yaz(yol, x)
    return _hizlandir(x, hiz)
