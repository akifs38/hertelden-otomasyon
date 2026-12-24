"""Kısa animasyon hikâye motoru: ses → zaman çizelgesi → kareler → müzik/efekt → mp4.

Bölümün çizim modülü (reels/dram/<cizim_modulu>.py) şunları tanımlar:
  SAHNELER = [dict(ciz=fonk, bas=.10, son=.35, gecis='kes'|'eri'|'siyah'|'beyaz', gs=.4), ...]  (satır başına bir sahne)
  EFEKT    = [(sahne, 'kelime' ya da saniye, 'tur', kazanç), ...]
  YOGUNLUK = [(sahne, 'kelime' ya da saniye, 0..1), ...]   müziğin gücü
ciz(c, t, d, k): t sahne saniyesi, d sahne süresi, k('kelime') o kelimenin söylendiği an.
"""
import importlib
import json
import math
import os
import re
import subprocess
import sys
import wave
from multiprocessing import get_context

import numpy as np

SR, FPS = 44100, 30


def _yalin(k):
    k = k.replace('İ', 'i').replace('I', 'ı').lower()
    return re.sub(r"[^\wçğıöşüâîû]", '', k)


class Zaman:
    def __init__(self, satirlar, sesler, sahneler, kuyruk=1.3):
        from belgesel import kelime_zamanlari
        self.metin, self.ses = satirlar, sesler
        self.kel, self.t0, self.bas, self.d = [], [], [], []
        t = 0.0
        for i, (m, x, s) in enumerate(zip(satirlar, sesler, sahneler)):
            b = s.get('bas', .12)
            d = round((b + len(x) / SR + s.get('son', .38) + (kuyruk if i == len(satirlar) - 1 else 0)) * FPS) / FPS
            self.kel.append([(w, a + b, z + b) for w, a, z in kelime_zamanlari(m, x)])
            self.t0.append(t)
            self.bas.append(b)
            self.d.append(d)
            t += d
        self.toplam = t

    def an(self, i, kelime, sira=0):
        if not isinstance(kelime, str):
            return float(kelime) if kelime >= 0 else self.d[i] + kelime
        h, ks, say = [_yalin(q) for q in kelime.split()], self.kel[i], 0
        for j in range(len(ks)):
            if all(j + m < len(ks) and _yalin(ks[j + m][0]).startswith(q) for m, q in enumerate(h)):
                if say == sira:
                    return ks[j][1]
                say += 1
        raise ValueError(f'"{kelime}" {i}. satırda yok: {self.metin[i]}')


def altyazi_gruplari(kel):
    """2-4 kelimelik, tırnak ve noktalamaya saygılı gruplar: [(kelimeler, söz mü)]"""
    g, cur, soz = [], [], False
    for w in kel:
        ac = '“' in w[0]
        if ac and cur:
            g.append((cur, soz))
            cur = []
        if ac:
            soz = True
        if cur and (len(cur) >= 4 or sum(len(q[0]) + 1 for q in cur) + len(w[0]) > 21):
            g.append((cur, soz))
            cur = []
        cur.append(w)
        if re.search(r'[.,:;!?…]”?$', w[0]) and (len(cur) >= 2 or re.search(r'[.:!?]”?$', w[0])):
            g.append((cur, soz))
            cur = []
        if '”' in w[0]:
            if cur:
                g.append((cur, soz))
                cur = []
            soz = False
    if cur:
        g.append((cur, soz))
    return g


# ------------------------------------------------------------------ çizim (alt süreçlerde)
_D = {}


def _hazirla(mod_ad, satirlar, dosya, ust):
    import skia  # noqa: F401
    z = np.load(dosya, allow_pickle=True)
    _D['mod'] = importlib.import_module(f'dram.{mod_ad}')
    _D['Z'] = Zaman(satirlar, [z[f's{i}'] for i in range(len(satirlar))], _D['mod'].SAHNELER, getattr(_D['mod'], 'KUYRUK', 1.3))
    _D['alt'] = [altyazi_gruplari(k) for k in _D['Z'].kel]
    _D['ust'] = ust


def _sahne(c, i, t):
    Z, s = _D['Z'], _D['mod'].SAHNELER[i]
    c.save()
    s['ciz'](c, t, Z.d[i], lambda kel, sira=0: Z.an(i, kel, sira))
    c.restore()


def _kare(c, T):
    import skia
    from .cizim import by, gren, yaz, gen, W, H, yum, cl, katman, rk, kon, cik, dg
    Z, mod = _D['Z'], _D['mod']
    i = max(j for j in range(len(Z.t0)) if Z.t0[j] <= T + 1e-6)
    t = T - Z.t0[i]
    s = mod.SAHNELER[i]
    c.clear(rk('#05070F'))
    g, gs = s.get('gecis', 'kes'), s.get('gs', .4)
    if i and g != 'kes' and t < gs:
        p = t / gs
        if g == 'eri':
            _sahne(c, i - 1, Z.d[i - 1] + t)
            with katman(c, yum(p)):
                _sahne(c, i, t)
        else:
            renk = '#05070F' if g == 'siyah' else '#FFF6E6'
            if p < .45:
                _sahne(c, i - 1, Z.d[i - 1] + t)
                c.drawRect(skia.Rect(0, 0, W, H), by(renk, yum(p / .45)))
            else:
                _sahne(c, i, t)
                c.drawRect(skia.Rect(0, 0, W, H), by(renk, 1 - yum((p - .45) / .55)))
    else:
        _sahne(c, i, t)
    gren(c, int(T * FPS), .10)
    # üst künye
    c.drawRect(skia.Rect(0, 0, W, 330), by('#000000', .55, shader=dg(0, 120, 0, 330, [('#05070F', .75), ('#05070F', 0)])))
    yaz(c, '@hertelden.60snbilgi', 64, 262, 'sans', 27, '#FFFFFF', .78, hiza='sol', golge=.5)
    yaz(c, _D['ust'], W - 64, 262, 'kalin', 29, '#FFD79A', .95, hiza='sag', golge=.5, aralik=1.5)
    # altyazı
    if s.get('altyazi', True):
        for kel, soz in _D['alt'][i]:
            pass
        G = _D['alt'][i]
        for j, (kel, soz) in enumerate(G):
            a = kel[0][1] - .06
            b = G[j + 1][0][0][1] - .06 if j + 1 < len(G) else kel[-1][2] + .30
            b = min(b, kel[-1][2] + .55)
            if a <= t < b:
                ad, boy = ('egik', 70) if soz else ('kalin', 68)
                metin = [w[0] for w in kel]
                bos = gen(' ', ad, boy) * 1.05
                gg = [gen(m, ad, boy) for m in metin]
                top = sum(gg) + bos * (len(gg) - 1)
                k = min(1, 930 / top)
                gir_ = cik((t - a) / .16)
                cik_ = cl((b - t) / .10)
                with kon(c, W / 2, s.get('alt_y', 1452) + 14 * (1 - gir_), k * (.94 + .06 * gir_)):
                    x = -top / 2
                    c.drawRoundRect(skia.Rect(x - 34, -78, -x + 34, 34), 50, 50, by('#05070F', .46 * gir_ * cik_, bulan=30))
                    for m, w, q in zip(metin, kel, gg):
                        akt = w[1] - .05 <= t
                        yaz(c, m, x, 0, ad, boy, '#FFD08A' if (akt and t < w[2] + .04) else '#FFFFFF', gir_ * cik_ * (1 if akt else .62), hiza='sol', golge=1)
                        x += q + bos
                break


def _parca(is_):
    no, k0, k1, yol = is_
    import skia
    s = skia.Surface.MakeRasterN32Premul(1080, 1920)
    c = s.getCanvas()
    tmp = yol[:-4] + '.tmp.mp4'
    p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgra', '-s', '1080x1920', '-r', str(FPS), '-i', '-',
                          '-an', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '21', '-pix_fmt', 'yuv420p', '-g', '60', '-threads', '1', tmp],
                         stdin=subprocess.PIPE)
    for k in range(k0, k1):
        _kare(c, k / FPS)
        p.stdin.write(s.makeImageSnapshot().tobytes())
    p.stdin.close()
    if p.wait() != 0:
        raise RuntimeError('ffmpeg parça hatası')
    os.replace(tmp, yol)
    return no


# ------------------------------------------------------------------ ses karışımı
def _miks(Z, mod, yol):
    from . import sesler as S
    n = int(Z.toplam * SR)
    ses = np.zeros(n)
    win = int(.05 * SR)
    for i, x in enumerate(Z.ses):
        e = np.sqrt(np.convolve(x ** 2, np.ones(win) / win, 'same'))
        x = x / (np.sqrt(np.mean(x[e > e.max() * .15] ** 2)) + 1e-9) * .16
        # cümle içinde sönen yerleri yumuşakça yükselt (telefonda da anlaşılsın)
        w2 = int(.40 * SR)
        e = np.sqrt(np.convolve(x ** 2, np.ones(w2) / w2, 'same')) + 1e-9
        g = np.where(e > e.max() * .13, np.clip((.15 / e) ** .60, .70, 2.3), 1.0)
        x = x * np.convolve(g, np.ones(int(.25 * SR)) / int(.25 * SR), 'same')
        i0 = int((Z.t0[i] + Z.bas[i]) * SR)
        L = min(len(x), n - i0)
        ses[i0:i0 + L] += x[:L]
    ses = S.bant(ses, 75, 13000, 2)
    ses = np.tanh(ses * 1.5) / 1.5
    kon_ = np.convolve((np.abs(ses) > .012).astype(float), np.ones(int(.5 * SR)) / int(.5 * SR), 'same')
    kon_ = np.convolve(np.clip(kon_ * 2.2, 0, 1), np.ones(int(.6 * SR)) / int(.6 * SR), 'same')
    pts = sorted((Z.t0[i] + Z.an(i, k), v) for i, k, v in mod.YOGUNLUK)
    tx, vx = [p[0] for p in pts], [p[1] for p in pts]
    yog = lambda t: float(np.interp(t, tx, vx))
    mj = getattr(mod, 'MAJOR', None)
    m = S.muzik(Z.toplam, yog, Z.t0[mj[0]] + Z.an(*mj) if mj else None, bas_olcu=getattr(mod, 'BAS_OLCU', 0))[:n]
    m = m / (np.sqrt(np.mean(m[np.abs(m).max(1) > 1e-3] ** 2)) + 1e-9) * .16 * 10 ** (-9.5 / 20)
    m *= (1 - .52 * kon_)[:, None]
    ort = S.ruzgar(Z.toplam + 1, 1.0)[:n]
    rz = sorted((Z.t0[i] + Z.an(i, k), v) for i, k, v in getattr(mod, 'RUZGAR', [(0, 0, .5)]))
    ort *= np.interp(np.arange(n) / SR, [p[0] for p in rz], [p[1] for p in rz])[:, None] * (1 - .35 * kon_)[:, None]
    ef = np.zeros((n, 2))
    for q in mod.EFEKT:
        i, k, tur, g = q[:4]
        x = S.efekt(tur) * g * .22
        t = Z.t0[i] + Z.an(i, k) + (q[4] if len(q) > 4 else 0)
        i0 = max(0, int(t * SR))
        i1 = min(n, i0 + len(x))
        if i1 > i0:
            ef[i0:i1] += x[:i1 - i0, None]
    ef = S.yanki(ef, .28)
    out = ses[:, None] + m + ort + ef
    fo = int(1.1 * SR)
    out[-fo:] *= np.linspace(1, 0, fo)[:, None] ** 1.3
    out = np.tanh(out * 1.1)
    out = out / np.abs(out).max() * .9
    with wave.open(yol, 'wb') as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes((out * 32767).astype('<i2').tobytes())


def _surec(b, sesler, gecici):
    os.makedirs(gecici, exist_ok=True)
    dosya = os.path.join(gecici, 'ses.npz')
    np.savez(dosya, **{f's{i}': x for i, x in enumerate(sesler)})
    mod_ad = b.get('cizim_modulu') or b['kimlik'].split('_', 1)[1]
    ust = b.get('ust') or f"{b['dizi']} · {b['bolum_no']}/{b['bolum_sayisi']}"
    return (mod_ad, list(b['satirlar']), dosya, ust)


def uret(b, sesler, gecici, mp4):
    arg = _surec(b, sesler, gecici)
    _hazirla(*arg)
    Z, mod = _D['Z'], _D['mod']
    N = int(round(Z.toplam * FPS))
    adet = max(1, math.ceil(N / 75))
    isler = [(k, k * N // adet, (k + 1) * N // adet, os.path.join(gecici, f'p{k:03d}.mp4')) for k in range(adet)]
    with get_context('spawn').Pool(os.cpu_count() or 2, _hazirla, arg) as p:
        for _ in p.imap_unordered(_parca, isler):
            pass
    lst = os.path.join(gecici, 'liste.txt')
    with open(lst, 'w') as f:
        f.writelines(f"file '{q[3]}'\n" for q in isler)
    wav = os.path.join(gecici, 'miks.wav')
    _miks(Z, mod, wav)
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', lst, '-i', wav, '-map', '0:v', '-map', '1:a',
                    '-c:v', 'copy', '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11', '-ar', '44100', '-c:a', 'aac', '-b:a', '192k', '-shortest',
                    '-movflags', '+faststart', mp4], check=True)
    return Z.toplam


def onizle(b, sesler, gecici, anlar, yol, sutun=5, olcek=.33):
    """geliştirme: verilen anların temas sayfası. anlar: saniye listesi ya da (sahne, saniye) listesi"""
    import skia
    _hazirla(*_surec(b, sesler, gecici))
    Z = _D['Z']
    w, h = int(1080 * olcek), int(1920 * olcek)
    S = skia.Surface(w * sutun, h * math.ceil(len(anlar) / sutun))
    s = skia.Surface.MakeRasterN32Premul(1080, 1920)
    for j, a in enumerate(anlar):
        T = Z.t0[a[0]] + (a[1] if a[1] >= 0 else Z.d[a[0]] + a[1]) if isinstance(a, tuple) else a
        c = s.getCanvas()
        c.save()
        _kare(c, min(T, Z.toplam - .04))
        c.restore()
        S.getCanvas().drawImageRect(s.makeImageSnapshot(), skia.Rect.MakeXYWH(j % sutun * w, j // sutun * h, w, h),
                                    skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear))
    S.makeImageSnapshot().save(yol)
    return Z
