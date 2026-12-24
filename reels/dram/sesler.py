"""Dizi müziği (keçeli piyano + yaylı yatak) ve ses efektleri. Hepsi numpy ile üretilir; hazır kayıt kullanılmaz."""
import functools

import numpy as np

SR = 44100


def hz(n):
    return 440 * 2 ** ((n - 69) / 12)


def alcak(x, f, kat=2):
    """tek kutuplu alçak geçiren (FFT ile, hızlı)"""
    n = len(x)
    X = np.fft.rfft(x)
    w = np.fft.rfftfreq(n, 1 / SR)
    return np.fft.irfft(X / (1 + (w / f) ** 2) ** (kat / 2), n)


def bant(x, f0, f1, kat=3):
    n = len(x)
    X = np.fft.rfft(x)
    w = np.fft.rfftfreq(n, 1 / SR) + 1e-6
    return np.fft.irfft(X / (1 + (w / f1) ** 2) ** (kat / 2) / (1 + (f0 / w) ** 2) ** (kat / 2), n)


@functools.lru_cache(256)
def nota(n, guc=.7, sure=3.2):
    f = hz(n)
    L = int(sure * SR)
    u = np.arange(L) / SR
    out = np.zeros(L)
    r = np.random.default_rng(n)
    for h in range(1, 12):
        fh = f * h * np.sqrt(1 + .00035 * h * h)
        if fh > 7000:
            break
        a = np.exp(-(h - 1) * (.95 - .35 * guc)) * (1 if h != 7 else .4)
        dk = (.55 + .42 * h) * (f / 260) ** .45
        zarf = .72 * np.exp(-u * dk * 1.7) + .28 * np.exp(-u * dk * .45)
        for det in (-.00035, .0004):
            out += .5 * a * zarf * np.sin(2 * np.pi * fh * (1 + det) * u + r.uniform(0, 6.28))
    tok = r.normal(0, 1, L) * np.exp(-u * 90)
    out += .10 * alcak(tok, 900)
    out *= np.minimum(1, u / .004) * np.minimum(1, (sure - u) / .25)
    return out * guc


@functools.lru_cache(4)
def _oda(sure=2.8, tohum=1):
    r = np.random.default_rng(tohum)
    L = int(sure * SR)
    u = np.arange(L) / SR
    ir = []
    for _ in range(2):
        x = r.normal(0, 1, L) * np.exp(-u * 2.3) * np.minimum(1, u / .012)
        x = alcak(x, 3200, 2)
        ir.append(x / np.sqrt(np.sum(x ** 2)))
    return np.stack(ir, 1)


def yanki(st, islak=.30, sure=2.8):
    ir = _oda(sure)
    n = len(st) + len(ir)
    N = 1 << int(np.ceil(np.log2(n)))
    y = np.stack([np.fft.irfft(np.fft.rfft(st[:, k], N) * np.fft.rfft(ir[:, k], N), N)[:len(st)] for k in (0, 1)], 1)
    return st * (1 - islak * .4) + y * islak


# Re minör: 8 ölçü
AKOR = [[38, 57, 62, 65], [34, 58, 62, 65], [41, 57, 60, 65], [36, 55, 60, 64],
        [38, 57, 62, 65], [34, 58, 62, 65], [31, 55, 58, 62], [33, 55, 61, 64]]
EZGI = [[(0, 74, .8), (2, 76, .5), (3, 77, .65)], [(0, 74, .7), (2.5, 70, .5)], [(0, 69, .6), (1.5, 72, .55), (2.5, 77, .7)], [(0, 76, .75)],
        [(0, 77, .8), (1.5, 76, .55), (2.5, 74, .6)], [(0, 74, .6), (2, 77, .7)], [(0, 70, .55), (1, 74, .6), (2, 79, .8)], [(0, 76, .75), (2, 73, .6)]]
# Fa majör: umutlu kapanış
AKOR_M = [[41, 57, 60, 65], [36, 55, 60, 64], [38, 57, 62, 65], [34, 58, 62, 65],
          [41, 57, 60, 69], [36, 55, 64, 67], [34, 58, 65, 70], [41, 60, 65, 69]]
EZGI_M = [[(0, 77, .8), (2, 79, .6), (3, 81, .7)], [(0, 79, .75), (2.5, 76, .5)], [(0, 74, .6), (1.5, 77, .6), (2.5, 81, .8)], [(0, 82, .8), (2, 81, .6)],
          [(0, 84, .85), (2, 81, .6)], [(0, 79, .7), (2, 76, .6)], [(0, 77, .7), (1.5, 74, .5), (2.5, 77, .7)], [(0, 81, .8)]]


def muzik(toplam, yog, major_t=None, bpm=66, bas_olcu=0):
    """yog(t) → 0..1 yoğunluk. major_t: bu saniyeden sonra majöre geçer. Stereo döner."""
    n = int((toplam + 3.5) * SR)
    pi, yay = np.zeros((n, 2)), np.zeros((n, 2))
    v = 60 / bpm
    olcu = 4 * v
    r = np.random.default_rng(12)

    def ekle(hedef, x, t, pan, g):
        i0 = int(t * SR)
        i1 = min(n, i0 + len(x))
        if i0 < 0 or i1 <= i0:
            return
        hedef[i0:i1, 0] += x[:i1 - i0] * g * np.cos(pan * np.pi / 2)
        hedef[i0:i1, 1] += x[:i1 - i0] * g * np.sin(pan * np.pi / 2)

    for b in range(int(toplam / olcu) + 1):
        t0 = b * olcu
        mj = major_t is not None and t0 >= major_t - .1
        A = (AKOR_M if mj else AKOR)[(b + bas_olcu) % 8]
        E = (EZGI_M if mj else EZGI)[(b + bas_olcu) % 8]
        y = yog(t0 + .3)
        # sol el
        ekle(pi, nota(A[0], .62, 4.5), t0, .38, .55 * (.4 + .6 * y))
        for k, m in enumerate((1, 2, 3, 2, 1, 3, 2)):
            tt = t0 + (k + 1) * v / 2 + r.normal(0, .008)
            yy = yog(tt)
            if yy > .22 and (yy > .5 or k % 2 == 1):
                ekle(pi, nota(A[m], .42 + .12 * yy, 2.6), tt, .45, .30 * yy)
        # ezgi
        for (bv, nn, g) in E:
            tt = t0 + bv * v + r.normal(0, .010)
            yy = yog(tt)
            if yy > .12:
                ekle(pi, nota(nn, g, 3.6), tt, .60, .62 * (.45 + .55 * yy))
                if yy > .85:
                    ekle(pi, nota(nn + 12, g * .7, 3.0), tt + .01, .66, .20 * yy)
        # yaylı yatak
        L = int((olcu + 1.6) * SR)
        u = np.arange(L) / SR
        z = np.minimum(1, u / 1.3) * np.clip((olcu + 1.6 - u) / 1.6, 0, 1)
        for i, nn in enumerate(A[1:] + [A[0] + 12]):
            f = hz(nn)
            for s, (det, pan) in enumerate(((-.0024, .15), (.0019, .85), (.0004, .5))):
                x = np.zeros(L)
                vib = 1 + .0016 * np.sin(2 * np.pi * (4.6 + .3 * s) * u + i)
                faz = 2 * np.pi * f * (1 + det) * np.cumsum(vib) / SR
                for h in range(1, 7):
                    x += np.sin(h * faz + r.uniform(0, 6.28)) / h ** 1.55
                ekle(yay, x * z * .05 * (.25 + .75 * yog(t0 + olcu * .5)), t0, pan, 1.0)
    for k in (0, 1):
        yay[:, k] = alcak(yay[:, k], 1500, 2)
        pi[:, k] = alcak(pi[:, k], 3600, 2)
    st = yanki(pi, .42) + yanki(yay, .35) * .9
    g = np.interp(np.arange(n) / SR, np.arange(0, toplam + 4, .05), [.0 + yog(x) for x in np.arange(0, toplam + 4, .05)])
    g = np.where(g < .02, 0, .35 + .65 * g)
    k = int(.35 * SR)
    g = np.convolve(g, np.ones(k) / k, 'same')
    return st * g[:, None]


# ------------------------------------------------------------------ ortam ve efektler
def ruzgar(sure, guc=1.0, tohum=2):
    n = int(sure * SR)
    r = np.random.default_rng(tohum)
    t = np.arange(n) / SR
    out = []
    for k in range(2):
        a = bant(r.normal(0, 1, n), 180, 620, 3)
        b = bant(r.normal(0, 1, n), 700, 1500, 4)
        m1 = .55 + .45 * np.sin(2 * np.pi * .13 * t + k * .7) * np.sin(2 * np.pi * .071 * t + 1.1)
        m2 = np.clip(np.sin(2 * np.pi * .10 * t + .6 + k * .4), 0, 1) ** 2
        out.append(a / a.std() * m1 + .45 * b / b.std() * m2)
    return np.stack(out, 1) * .05 * guc


def _e(L):
    return np.arange(int(L * SR)) / SR


def efekt(tur):
    r = np.random.default_rng(abs(hash(tur)) % 1000 if False else len(tur) * 7 + ord(tur[0]))
    if tur == 'gum':        # derin vuruş
        u = _e(2.6)
        x = np.sin(2 * np.pi * (38 * u + 46 / 9 * (1 - np.exp(-9 * u)))) * np.exp(-u * 2.1)
        return x + .25 * alcak(r.normal(0, 1, len(u)), 400) * np.exp(-u * 9)
    if tur == 'kalp':       # tek kalp atışı (iki vuruş)
        u = _e(.8)
        x = np.zeros(len(u))
        for t0, g in ((0, 1), (.24, .7)):
            w = np.clip(u - t0, 0, None)
            x += g * np.sin(2 * np.pi * (46 * w + 28 / 22 * (1 - np.exp(-22 * w)))) * np.exp(-w * 15) * (u >= t0)
        return x * 1.1
    if tur == 'ters':       # kabaran nefes
        u = _e(1.6)
        return bant(r.normal(0, 1, len(u)), 250, 2400, 2) * (u / 1.6) ** 3 * .8
    if tur == 'kagit':
        u = _e(.42)
        x = bant(r.normal(0, 1, len(u)), 1800, 7500, 2)
        z = sum(np.exp(-((u - c) / w) ** 2) * g for c, w, g in ((.05, .02, .8), (.12, .03, 1), (.21, .04, .6), (.31, .03, .35)))
        return x * z * .55
    if tur == 'kilit':
        u = _e(.5)
        x = np.zeros(len(u))
        for t0, f, g in ((0, 1900, .6), (.012, 820, .9), (.15, 300, .8)):
            w = np.clip(u - t0, 0, None)
            x += g * (np.sin(2 * np.pi * f * w) + .5 * np.sin(2 * np.pi * f * 2.7 * w)) * np.exp(-w * 55) * (u >= t0)
        return x * .5 + alcak(r.normal(0, 1, len(u)), 1800) * np.exp(-u * 26) * .5
    if tur == 'cekmece':    # ahşap sürtünme
        u = _e(.75)
        return bant(r.normal(0, 1, len(u)), 140, 900, 2) * np.sin(np.pi * u / .75) ** 1.5 * (.7 + .3 * np.sin(2 * np.pi * 23 * u)) * .8
    if tur == 'sis':        # örgü şişi
        u = _e(.10)
        return (np.sin(2 * np.pi * 2300 * u) + .6 * np.sin(2 * np.pi * 3650 * u)) * np.exp(-u * 95) * .30
    if tur == 'tik':        # saat
        u = _e(.08)
        return (np.sin(2 * np.pi * 1500 * u) + .7 * np.sin(2 * np.pi * 2900 * u)) * np.exp(-u * 130) * .5
    if tur == 'ufle':       # alevin sönmesi
        u = _e(.9)
        return bant(r.normal(0, 1, len(u)), 300, 1500, 2) * np.minimum(1, u / .06) * np.exp(-u * 5) * .7
    if tur == 'duduk':      # uzak tren düdüğü
        u = _e(2.6)
        z = np.minimum(1, u / .25) * np.clip((2.6 - u) / 1.1, 0, 1)
        x = sum(g * np.sin(2 * np.pi * f * (1 - .012 * np.exp(-u * 6)) * u) for f, g in ((311, 1), (370, .8), (466, .7), (622, .25)))
        return alcak((x + .25 * bant(r.normal(0, 1, len(u)), 300, 1600)) * z, 1300) * .35
    if tur == 'cuf':        # buharlı tren: hızlanan solumalar
        u = _e(5.0)
        x, t0, ar_ = np.zeros(len(u)), .1, .62
        ns = bant(r.normal(0, 1, len(u)), 160, 1700, 2)
        while t0 < 4.8:
            w = np.clip(u - t0, 0, None)
            x += ns * np.exp(-w * 11) * (u >= t0) * np.minimum(1, w / .012) * (1 - .55 * t0 / 5)
            t0 += ar_
            ar_ = max(.24, ar_ * .90)
        return x * .6
    if tur == 'can':        # istasyon çanı
        u = _e(2.4)
        return sum(g * np.sin(2 * np.pi * f * u) * np.exp(-u * d) for f, g, d in ((880, 1, 1.8), (1760, .5, 2.8), (2217, .35, 3.6), (2960, .25, 5))) * .30
    if tur == 'kapi':       # kapı açılması + rüzgâr
        u = _e(1.8)
        g = np.sin(2 * np.pi * (170 * u + 60 * u * u)) * np.sin(2 * np.pi * 21 * u) * np.exp(-((u - .35) / .22) ** 2)
        return .25 * alcak(g, 1200) + bant(r.normal(0, 1, len(u)), 200, 900) * np.minimum(1, u / .5) * np.exp(-u * 1.3) * .8
    if tur == 'cig':        # uzak çığ uğultusu
        u = _e(4.2)
        return alcak(r.normal(0, 1, len(u)), 130, 3) * np.minimum(1, u / 1.4) * np.clip((4.2 - u) / 1.8, 0, 1) * 5.5
    if tur == 'makas':
        u = _e(.35)
        x = bant(r.normal(0, 1, len(u)), 2500, 9000, 2)
        return x * (np.exp(-((u - .05) / .02) ** 2) + np.exp(-((u - .19) / .025) ** 2)) * .6
    if tur == 'cocuk':      # uzakta çocuk neşesi yerine: küçük çıngırak
        u = _e(1.4)
        x = np.zeros(len(u))
        for k in range(7):
            t0 = .06 + k * .17
            w = np.clip(u - t0, 0, None)
            x += np.sin(2 * np.pi * (2100 + 260 * (k % 3)) * w) * np.exp(-w * 20) * (u >= t0)
        return x * .22
    if tur == 'gok':        # gök gürültüsü: çatırtı + uzun gümbürtü
        u = _e(4.5)
        cat = bant(r.normal(0, 1, len(u)), 900, 6500, 2) * np.exp(-u * 22) * (1 + .8 * np.sin(2 * np.pi * 31 * u))
        mod = 1 + .7 * np.sin(2 * np.pi * 1.3 * u + .5) * np.sin(2 * np.pi * .55 * u + 1.2)
        gum = alcak(r.normal(0, 1, len(u)), 150, 3) * np.minimum(1, u / .12) * np.exp(-u * .85) * mod
        x = .5 * cat / (np.abs(cat).max() + 1e-9) + gum / (np.abs(gum).max() + 1e-9)
        return x * 1.1
    if tur == 'dalga':      # kabarıp kırılan dalga
        u = _e(2.8)
        z = np.minimum(1, (u / .55) ** 2) * np.exp(-np.clip(u - .55, 0, None) * 1.6)
        x = bant(r.normal(0, 1, len(u)), 180, 2600, 2) * z + .5 * bant(r.normal(0, 1, len(u)), 2500, 8000, 2) * z * np.exp(-u * .8)
        return x / (np.abs(x).max() + 1e-9) * .9
    if tur == 'yelken':     # yelkenin rüzgârla dolması: çırpınma → tok bir "fump"
        u = _e(1.4)
        cir = bant(r.normal(0, 1, len(u)), 300, 3000, 2) * (.5 + .5 * np.sign(np.sin(2 * np.pi * (16 * u - 5 * u * u)))) * np.exp(-u * 4) * (u < .45)
        w = np.clip(u - .42, 0, None)
        fump = (np.sin(2 * np.pi * (70 * w + 40 / 14 * (1 - np.exp(-14 * w)))) * np.exp(-w * 9) + .6 * bant(r.normal(0, 1, len(u)), 120, 1400, 2) * np.exp(-w * 14)) * (u >= .42)
        x = .55 * cir / (np.abs(cir).max() + 1e-9) + fump / (np.abs(fump).max() + 1e-9)
        return x * .9
    if tur == 'halat':      # halatın ellerden kayması
        u = _e(.32)
        x = bant(r.normal(0, 1, len(u)), 700, 4800, 2) * np.sin(np.pi * u / .32) ** 2 * (.7 + .3 * np.sin(2 * np.pi * 55 * u))
        x += .3 * np.sin(2 * np.pi * (210 + 90 * u) * u) * np.sin(np.pi * u / .32)
        return x / (np.abs(x).max() + 1e-9) * .6
    if tur == 'marti':      # uzakta iki martı çığlığı
        u = _e(1.3)
        x = np.zeros(len(u))
        for t0, f0, g in ((.0, 1750, 1.0), (.42, 1600, .8), (.62, 1650, .55)):
            w = np.clip(u - t0, 0, None)
            L = .30
            z = np.sin(np.pi * np.clip(w / L, 0, 1)) ** 1.5 * (w < L)
            f = f0 * (1 - .32 * w / L) * (1 + .012 * np.sin(2 * np.pi * 28 * w))
            faz = 2 * np.pi * np.cumsum(f) / SR
            x += g * z * (np.sin(faz) + .45 * np.sin(2 * faz) + .2 * np.sin(3 * faz))
        return alcak(x, 4200) / (np.abs(x).max() + 1e-9) * .35
    if tur == 'bardak':     # ince belli çay bardağının tabağa değmesi (Her Gün İlk Kez)
        u = _e(1.4)
        x = np.zeros(len(u))
        for f, g, d in ((2950, 1.0, 5.5), (4180, .55, 7), (5420, .35, 9), (1480, .25, 4)):
            x += g * np.sin(2 * np.pi * f * u) * np.exp(-u * d)
        x += .5 * bant(r.normal(0, 1, len(u)), 1500, 7000, 2) * np.exp(-u * 60)
        return x / (np.abs(x).max() + 1e-9) * .45
    if tur == 'kalem':      # kâğıda yazan kalem
        u = _e(1.8)
        z = np.zeros(len(u))
        t0 = 0.0
        while t0 < 1.6:
            L = .08 + .14 * r.random()
            z += np.sin(np.pi * np.clip((u - t0) / L, 0, 1)) ** 2 * ((u >= t0) & (u < t0 + L)) * (.5 + .5 * r.random())
            t0 += L + .03 + .08 * r.random()
        x = bant(r.normal(0, 1, len(u)), 1800, 6500, 2) * z
        return x / (np.abs(x).max() + 1e-9) * .30
    raise KeyError(tur)
