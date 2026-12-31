"""Yatay (1920x1080) uzun animasyon motoru: YouTube için. Dikey motor.py'nin kardeşi; çizim yardımcıları cizim.py'den gelir.

Çizim modülü şunları tanımlar:
  SAHNELER = [dict(ciz=fonk, bas=.3, son=.7, gecis='eri'|'kes'|'siyah', gs=.6), ...]   (satır başına bir sahne)
  EFEKT    = [(sahne, 'kelime' ya da saniye, 'tur', kazanç[, kayma]), ...]
  YOGUNLUK = [(sahne, 'kelime' ya da saniye, 0..1), ...]
  RUZGAR, DENIZ = [(sahne, an, 0..1), ...]   ortam sesleri
  SOZ      = {sahne: ['Hz. Musa', 'Hızır', ...]}   tırnak içi sözlerin sırayla sahipleri (altyazı etiketi)
  kapak(c) = 1280x720 kapak resmi
ciz(c, t, d, k): t sahne saniyesi, d sahne süresi, k('kelime'[, sıra]) o kelimenin söylendiği an.
"""
import importlib
import math
import os
import re
import subprocess
import wave
from multiprocessing import get_context

import numpy as np

from . import cizim as _c
_c.W, _c.H = 1920, 1080  # cizim.py'deki kamera/gren/vinyet yatay kareye göre çalışsın (bu süreçte)

SR, FPS, W, H = 44100, 24, 1920, 1080


def _yalin(k):
    k = k.replace('İ', 'i').replace('I', 'ı').lower()
    return re.sub(r"[^\wçğıöşüâîû]", '', k)


def kutu(x, w):
    """hızlı hareketli ortalama (np.convolve(ones/w, 'same') yerine)"""
    w = max(1, int(w))
    s = np.cumsum(np.concatenate([np.zeros(w // 2 + 1), x, np.zeros(w - w // 2)]))
    return (s[w:] - s[:-w])[:len(x)] / w


def _hece(k):
    return max(1, sum(q in 'aeıioöuüâîûAEIİOÖUÜÂÎÛ' for q in k))


def hizala(metin, x):
    """Uzun paragrafta kelime anları: noktalama durakları ile sesteki sessizlikler dinamik programlamayla eşlenir."""
    kel = metin.split()
    env = np.sqrt(kutu(x ** 2, .02 * SR))[::220]
    dt = 220 / SR
    var = env > np.percentile(env, 95) * .09
    idx = np.where(var)[0]
    t0, t1 = idx[0] * dt, (idx[-1] + 1) * dt
    bos, i, n = [], idx[0], idx[-1]
    while i < n:
        if not var[i]:
            j = i
            while j < n and not var[j]:
                j += 1
            if (j - i) * dt >= .08:
                bos.append((i * dt, j * dt))
            i = j
        else:
            i += 1
    ag = np.array([_hece(k) + .55 for k in kel])
    top = np.concatenate([[0], np.cumsum(ag)])
    kir = [(i, 1.0 if re.search(r'[.!?:]”?$', k) else .45) for i, k in enumerate(kel[:-1]) if re.search(r'[.,;:!?…]”?$', k)]
    uzun = [b for b in bos if b[1] - b[0] > .22]
    hiz = max(.05, (t1 - t0 - sum(b - a for a, b in uzun)) / top[-1])

    def bedel(k0, k1, s0, s1):
        w = (top[k1] - top[k0]) * hiz
        return ((s1 - s0 - w) / (.16 * w + .12)) ** 2
    # durum: (kırılma, boşluk) → (bedel, önceki)
    D = {(-1, -1): (0.0, None)}
    for bi, (ki, g) in enumerate(kir):
        for gi, (a, b) in enumerate(bos):
            en = None
            for (pb, pg), (m, _) in D.items():
                if pb >= bi or pg >= gi or bi - pb > 5:
                    continue
                k0 = kir[pb][0] + 1 if pb >= 0 else 0
                s0 = bos[pg][1] if pg >= 0 else t0
                atla = sum(1.6 * kir[q][1] for q in range(pb + 1, bi))
                kacan = sum(2.2 * min(.6, bos[q][1] - bos[q][0]) for q in range(pg + 1, gi))
                q = m + bedel(k0, ki + 1, s0, a) + atla + kacan - 1.5 * g * min(.7, b - a)
                if en is None or q < en[0]:
                    en = (q, (pb, pg))
            if en:
                D[(bi, gi)] = en
    son, en = (-1, -1), None
    for (pb, pg), (m, _) in D.items():
        k0 = kir[pb][0] + 1 if pb >= 0 else 0
        s0 = bos[pg][1] if pg >= 0 else t0
        q = m + bedel(k0, len(kel), s0, t1) + sum(1.6 * kir[z][1] for z in range(pb + 1, len(kir))) \
            + sum(2.2 * min(.6, bos[z][1] - bos[z][0]) for z in range(pg + 1, len(bos)))
        if en is None or q < en:
            son, en = (pb, pg), q
    es = []
    while son != (-1, -1):
        es.append(son)
        son = D[son][1]
    out, k0, s0 = [], 0, t0
    for pb, pg in es[::-1] + [(None, None)]:
        k1, s1, s2 = (len(kel), t1, t1) if pb is None else (kir[pb][0] + 1, *bos[pg])
        r = (s1 - s0) / (top[k1] - top[k0])
        for k in range(k0, k1):
            out.append((kel[k], s0 + (top[k] - top[k0]) * r, s0 + (top[k + 1] - top[k0]) * r))
        k0, s0 = k1, s2
    return out


class Zaman:
    def __init__(self, satirlar, sesler, sahneler, kuyruk=6.0):
        self.metin, self.ses = satirlar, sesler
        self.kel, self.t0, self.bas, self.d = [], [], [], []
        t = 0.0
        for i, (m, x, s) in enumerate(zip(satirlar, sesler, sahneler)):
            b = s.get('bas', .30)
            d = round((b + len(x) / SR + s.get('son', .70) + (kuyruk if i == len(satirlar) - 1 else 0)) * FPS) / FPS
            self.kel.append([(w, a + b, z + b) for w, a, z in hizala(m, x)])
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


def altyazi(kel, sahipler=(), en=46):
    """Tek satırlık altyazı parçaları: [(metin, baş, son, konuşan ya da None)]"""
    out, cur, soz, no = [], [], False, 0

    def bas():
        nonlocal cur
        if cur:
            out.append([' '.join(w[0] for w in cur), cur[0][1], cur[-1][2], (sahipler[no - 1] if soz and no - 1 < len(sahipler) else None)])
        cur = []
    for w in kel:
        if '“' in w[0]:
            bas()
            soz, no = True, no + 1
        if cur and sum(len(q[0]) + 1 for q in cur) + len(w[0]) > en:
            bas()
        cur.append(w)
        uz = sum(len(q[0]) + 1 for q in cur)
        if re.search(r'[.!?:]”?,?$', w[0]) or (re.search(r'[,;]$', w[0]) and uz > 20) or '”' in w[0]:
            bas()
        if '”' in w[0]:
            soz = False
    bas()
    return out


# ------------------------------------------------------------------ çizim (alt süreçlerde)
_D = {}


def _hazirla(mod_ad, satirlar, dosya):
    z = np.load(dosya, allow_pickle=True)
    _D['mod'] = m = importlib.import_module(f'dram.{mod_ad}')
    _D['Z'] = Z = Zaman(satirlar, [z[f's{i}'] for i in range(len(satirlar))], m.SAHNELER, getattr(m, 'KUYRUK', 6.0))
    soz = getattr(m, 'SOZ', {})
    _D['alt'] = [altyazi(k, soz.get(i, ())) for i, k in enumerate(Z.kel)]


def _sahne(c, i, t):
    Z = _D['Z']
    c.save()
    _D['mod'].SAHNELER[i]['ciz'](c, t, Z.d[i], lambda kel, sira=0: Z.an(i, kel, sira))
    c.restore()


def _kare(c, T, alt=True):
    import skia
    from .cizim import by, gren, yaz, gen, yum, cl, katman, rk, cik, dg
    Z, mod = _D['Z'], _D['mod']
    i = max(j for j in range(len(Z.t0)) if Z.t0[j] <= T + 1e-6)
    t = T - Z.t0[i]
    s = mod.SAHNELER[i]
    c.clear(rk('#05070F'))
    g, gs = s.get('gecis', 'eri'), s.get('gs', .7)
    if i and g != 'kes' and t < gs:
        p = t / gs
        if g == 'eri':
            _sahne(c, i - 1, Z.d[i - 1] + t)
            with katman(c, yum(p)):
                _sahne(c, i, t)
        elif p < .45:
            _sahne(c, i - 1, Z.d[i - 1] + t)
            c.drawRect(skia.Rect(0, 0, W, H), by('#05070F', yum(p / .45)))
        else:
            _sahne(c, i, t)
            c.drawRect(skia.Rect(0, 0, W, H), by('#05070F', 1 - yum((p - .45) / .55)))
    else:
        _sahne(c, i, t)
    gren(c, int(T * FPS), .08)
    if not alt or not s.get('altyazi', True):
        return
    A = _D['alt'][i]
    for j, (m, a, b, kim) in enumerate(A):
        a -= .08
        b2 = min(b + .45, A[j + 1][1] - .08) if j + 1 < len(A) else b + .45
        if a <= t < b2:
            if j == 0 or a - .02 > A[j - 1][2]:
                gr = cik((t - a) / .14)
            else:
                gr = 1
            al = gr * cl((b2 - t) / .08)
            c.drawRect(skia.Rect(0, 820, W, H), by('#000000', .85 * al, shader=dg(0, 820, 0, H, [('#04060E', 0), ('#04060E', .62), ('#04060E', .86)])))
            boy = 54
            while gen(m, 'sans', boy) > 1640:
                boy -= 2
            yaz(c, m, W / 2, 996, 'sans', boy, '#FFFFFF' if not kim else '#FFE7C2', al, golge=1)
            if kim:
                hz = kim == 'Hızır'
                r = '#7FD6A2' if hz else '#FFC670'
                wg = gen(kim, 'sansb', 27) + 44
                c.drawRoundRect(skia.Rect.MakeXYWH(W / 2 - wg / 2, 896, wg, 42), 21, 21, by('#05070F', .72 * al))
                c.drawRoundRect(skia.Rect.MakeXYWH(W / 2 - wg / 2, 896, wg, 42), 21, 21, _c.cz(r, 2, .8 * al))
                yaz(c, kim, W / 2, 926, 'sansb', 27, r, al)
            break


def _parca(is_):
    no, k0, k1, yol = is_
    import skia
    s = skia.Surface.MakeRasterN32Premul(W, H)
    c = s.getCanvas()
    tmp = yol[:-4] + '.tmp.mp4'
    p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgra', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                          '-an', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '19', '-pix_fmt', 'yuv420p', '-g', '48', '-threads', '1', tmp],
                         stdin=subprocess.PIPE)
    for k in range(k0, k1):
        _kare(c, k / FPS)
        p.stdin.write(s.makeImageSnapshot().tobytes())
    p.stdin.close()
    if p.wait() != 0:
        raise RuntimeError('ffmpeg parça hatası')
    os.replace(tmp, yol)
    return no


# ------------------------------------------------------------------ ses
def _muzik(toplam, yog, major_t):
    """Aynı ezginin üç perde/tempo hâli: uzun videoda tekdüze olmasın. Parçalar 4 sn'lik geçişle bağlanır."""
    from . import sesler as S
    n = int(toplam * SR)
    out = np.zeros((n, 2))
    sinir = [0, toplam * .30, toplam * .62, toplam]
    ayar = [(62, 0, 0), (66, -3, 3), (63, 0, 1)]
    for q in range(3):
        a, b = sinir[q] - (2 if q else 0), sinir[q + 1] + (2 if q < 2 else 0)
        bpm, kay, bo = ayar[q]
        o = 2 ** (kay / 12)
        L = (b - a) * o + 1
        mj = (major_t - a) * o if q == 2 and major_t else None
        m = S.muzik(L, lambda t, a=a, o=o: yog(a + t / o), mj, bpm=bpm / o, bas_olcu=bo)
        k = int((b - a) * SR)
        ix = np.arange(k) * o
        m = np.stack([np.interp(ix, np.arange(len(m)), m[:, e]) for e in (0, 1)], 1)
        f = np.ones(k)
        w = int(4 * SR)
        if q:
            f[:w] *= np.linspace(0, 1, w)
        if q < 2:
            f[-w:] *= np.linspace(1, 0, w)
        i0 = int(a * SR)
        k = min(k, n - i0)
        out[i0:i0 + k] += m[:k] * f[:k, None]
    return out


def _miks(Z, mod, yol):
    from . import sesler as S
    n = int(Z.toplam * SR)
    ses = np.zeros(n)
    for i, x in enumerate(Z.ses):
        e = np.sqrt(kutu(x ** 2, .05 * SR))
        x = x / (np.sqrt(np.mean(x[e > e.max() * .15] ** 2)) + 1e-9) * .16
        e = np.sqrt(kutu(x ** 2, .40 * SR)) + 1e-9
        g = np.where(e > e.max() * .13, np.clip((.15 / e) ** .60, .70, 2.3), 1.0)
        x = x * kutu(g, .25 * SR)
        i0 = int((Z.t0[i] + Z.bas[i]) * SR)
        L = min(len(x), n - i0)
        ses[i0:i0 + L] += x[:L]
    ses = S.bant(ses, 75, 13000, 2)
    ses = np.tanh(ses * 1.5) / 1.5
    kon = kutu(np.clip(kutu((np.abs(ses) > .012).astype(float), .5 * SR) * 2.2, 0, 1), .6 * SR)

    def egri(ad, yedek):
        p = sorted((Z.t0[i] + Z.an(i, k), v) for i, k, v in getattr(mod, ad, yedek))
        return [q[0] for q in p], [q[1] for q in p]
    tx, vx = egri('YOGUNLUK', [(0, 0, .5)])
    mj = getattr(mod, 'MAJOR', None)
    m = _muzik(Z.toplam, lambda t: float(np.interp(t, tx, vx)), Z.t0[mj[0]] + Z.an(*mj) if mj else None)
    m = m / (np.sqrt(np.mean(m[np.abs(m).max(1) > 1e-3] ** 2)) + 1e-9) * .16 * 10 ** (-10.5 / 20)
    m *= (1 - .52 * kon)[:, None]
    zam = np.arange(n) / SR
    ort = np.zeros((n, 2))
    rz = S.ruzgar(40, 1.0)
    L = len(rz)
    w = int(2 * SR)
    rz[:w] = rz[:w] * np.linspace(0, 1, w)[:, None] + rz[-w:] * np.linspace(1, 0, w)[:, None]
    ix = np.arange(n) % (L - w)
    ort += rz[ix] * np.interp(zam, *egri('RUZGAR', [(0, 0, .3)]))[:, None]
    r = np.random.default_rng(8)
    D = 48
    den = np.zeros((D * SR, 2))
    for e in (0, 1):
        tb = S.bant(r.normal(0, 1, D * SR), 90, 900, 2)
        den[:, e] += tb / tb.std() * .35
    kir = S.efekt('dalga')
    for q in range(17):
        i0, pan, g = int((q * 2.8 + r.random()) * SR) % (D * SR), .25 + .5 * r.random(), .45 + .5 * r.random()
        yer = (i0 + np.arange(len(kir))) % (D * SR)
        den[yer, 0] += kir * g * (1 - pan) * 3
        den[yer, 1] += kir * g * pan * 3
    ort += den[np.arange(n) % (D * SR)] * .028 * np.interp(zam, *egri('DENIZ', [(0, 0, 0)]))[:, None]
    ort *= (1 - .35 * kon)[:, None]
    ef = np.zeros((n, 2))
    for q in mod.EFEKT:
        i, k, tur, g = q[:4]
        x = (mod.efekt(tur) if tur in getattr(mod, 'OZEL', ()) else S.efekt(tur)) * g * .22
        i0 = max(0, int((Z.t0[i] + Z.an(i, k) + (q[4] if len(q) > 4 else 0)) * SR))
        i1 = min(n, i0 + len(x))
        if i1 > i0:
            ef[i0:i1] += x[:i1 - i0, None]
    ef = S.yanki(ef, .28)
    out = ses[:, None] + m + ort + ef
    fo = int(2.5 * SR)
    out[-fo:] *= np.linspace(1, 0, fo)[:, None] ** 1.3
    out = np.tanh(out * 1.1)
    out = out / np.abs(out).max() * .9
    with wave.open(yol, 'wb') as f:
        f.setnchannels(2)
        f.setsampwidth(2)
        f.setframerate(SR)
        f.writeframes((out * 32767).astype('<i2').tobytes())


def _surec(b, sesler, gecici):
    os.makedirs(gecici, exist_ok=True)
    dosya = os.path.join(gecici, 'ses.npz')
    np.savez(dosya, **{f's{i}': x for i, x in enumerate(sesler)})
    return b['cizim_modulu'], list(b['satirlar']), dosya


def uret(b, sesler, gecici, mp4):
    arg = _surec(b, sesler, gecici)
    _hazirla(*arg)
    Z, mod = _D['Z'], _D['mod']
    N = int(round(Z.toplam * FPS))
    adet = max(1, math.ceil(N / 96))
    isler = [(k, k * N // adet, (k + 1) * N // adet, os.path.join(gecici, f'p{k:03d}.mp4')) for k in range(adet)]
    with get_context('spawn').Pool(os.cpu_count() or 2, _hazirla, arg) as p:
        for j, _ in enumerate(p.imap_unordered(_parca, isler)):
            if j % 20 == 0:
                print(f'  çizim {j + 1}/{adet}', flush=True)
    lst = os.path.join(gecici, 'liste.txt')
    with open(lst, 'w') as f:
        f.writelines(f"file '{q[3]}'\n" for q in isler)
    wav = os.path.join(gecici, 'miks.wav')
    _miks(Z, mod, wav)
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', lst, '-i', wav, '-map', '0:v', '-map', '1:a',
                    '-c:v', 'copy', '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11', '-ar', '44100', '-c:a', 'aac', '-b:a', '192k', '-shortest',
                    '-movflags', '+faststart', mp4], check=True)
    return Z


def kapak(b, yol):
    import skia
    mod = importlib.import_module(f"dram.{b['cizim_modulu']}")
    s = skia.Surface.MakeRasterN32Premul(W, H)
    mod.kapak(s.getCanvas())
    k = skia.Surface.MakeRasterN32Premul(1280, 720)
    k.getCanvas().drawImageRect(s.makeImageSnapshot(), skia.Rect.MakeWH(1280, 720), skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear))
    k.makeImageSnapshot().save(yol, skia.kJPEG, 92)


def onizle(b, sesler, gecici, anlar, yol, sutun=4, olcek=.33):
    """geliştirme: (sahne, saniye ya da 'kelime'[, kayma]) listesinden temas sayfası"""
    import skia
    _hazirla(*_surec(b, sesler, gecici))
    Z = _D['Z']
    w, h = int(W * olcek), int(H * olcek)
    S = skia.Surface(w * sutun, h * math.ceil(len(anlar) / sutun))
    s = skia.Surface.MakeRasterN32Premul(W, H)
    for j, a in enumerate(anlar):
        T = Z.t0[a[0]] + Z.an(a[0], a[1]) + (a[2] if len(a) > 2 else 0)
        c = s.getCanvas()
        c.save()
        _kare(c, min(T, Z.toplam - .05))
        c.restore()
        S.getCanvas().drawImageRect(s.makeImageSnapshot(), skia.Rect.MakeXYWH(j % sutun * w, j // sutun * h, w, h),
                                    skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear))
    S.makeImageSnapshot().save(yol, skia.kJPEG, 88)
    return Z
