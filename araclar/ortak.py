"""Ortak yardımcılar: bölüm bilgisi, sürüm parmak izi, GitHub Release işlemleri, GITHUB_OUTPUT."""
import glob, hashlib, json, os, re, subprocess
from datetime import datetime
from zoneinfo import ZoneInfo

KOK = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
TZ = ZoneInfo('Europe/Istanbul')


def bolum_bilgi(yol):
    metin = open(yol, encoding='utf-8').read()
    k = re.search(r"kimlik\s*=\s*['\"]([^'\"]+)['\"]", metin)
    z = re.search(r"zaman\s*=\s*['\"]([^'\"]+)['\"]", metin)
    if not (k and z):
        return None
    return k.group(1), datetime.strptime(z.group(1), '%Y-%m-%d %H:%M').replace(tzinfo=TZ)


def yayinlananlar():
    yol = os.path.join(KOK, 'yayinlananlar.json')
    return json.load(open(yol, encoding='utf-8')) if os.path.exists(yol) else {}


def bekleyenler():
    """Yayınlanmamış bölümler: [(zaman, yol, kimlik)] eskiden yeniye."""
    yay = yayinlananlar()
    out = []
    for yol in glob.glob(os.path.join(KOK, 'bolumler', '*.py')):
        b = bolum_bilgi(yol)
        if b and b[0] not in yay:
            out.append((b[1], os.path.relpath(yol, KOK), b[0]))
    return sorted(out)


def surum(yol):
    """Videoyu etkileyen her şeyin parmak izi: bölüm dosyası, çizim kodu, ses ayarı."""
    h = hashlib.sha1()
    for p in [os.path.join(KOK, yol)] + sorted(glob.glob(os.path.join(KOK, 'reels', '*.py'))):
        h.update(open(p, 'rb').read())
    h.update(os.environ.get('TTS_SES', 'Kore').encode())
    h.update(os.environ.get('TTS_STIL', '').encode())
    hiz = os.environ.get('TTS_HIZ', '') or '1.0'
    if float(hiz) != 1.0:
        h.update(f'hiz{float(hiz)}'.encode())
    return h.hexdigest()[:12]


def gh(*args, check=True):
    return subprocess.run(['gh', *args], capture_output=True, text=True, check=check)


def release_surum(kimlik):
    r = gh('release', 'view', f'onizleme-{kimlik}', '--json', 'body', '-q', '.body', check=False)
    if r.returncode != 0:
        return None
    m = re.search(r'surum:([0-9a-f]+)', r.stdout)
    return m.group(1) if m else None


def cikti_yaz(anahtar, deger):
    out = os.environ.get('GITHUB_OUTPUT')
    if out:
        with open(out, 'a') as f:
            f.write(f'{anahtar}={deger}\n')
    print(f'{anahtar}={deger}')
