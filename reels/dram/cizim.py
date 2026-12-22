"""Çizim yardımcıları (Skia): renk, geçiş, ışık, kar, örgü atkı, yazı."""
import functools
import math
import os
import re

import numpy as np
import skia

W, H, FPS = 1080, 1920, 30
KOK = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
FONT = os.path.join(KOK, 'fonts')

KIRMIZI, KIRMIZI_K, KIRMIZI_A = '#D42A3C', '#8A1226', '#FF6A66'
AMBER = '#FFC670'


# ------------------------------------------------------------------ zaman
def cl(x, a=0.0, b=1.0):
    return a if x < a else b if x > b else x


def ar(t, a, b):
    """t, a'dan b'ye giderken 0→1."""
    return cl((t - a) / (b - a)) if b != a else float(t >= a)


def yum(x):
    x = cl(x)
    return x * x * (3 - 2 * x)


def cik(x, n=3):
    return 1 - (1 - cl(x)) ** n


def gir(x, n=3):
    return cl(x) ** n


def lp(a, b, p):
    return a + (b - a) * p


def sek(x):
    """hafif taşan yaylanma"""
    x = cl(x)
    return 1 + 2.2 * (x - 1) ** 3 + 1.2 * (x - 1) ** 2


# ------------------------------------------------------------------ renk / boya
@functools.lru_cache(4096)
def _rgb(h):
    h = h.lstrip('#')
    h = ''.join(k * 2 for k in h) if len(h) == 3 else h
    return int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16)


def rk(h, a=1.0):
    r, g, b = _rgb(h)
    return skia.Color(r, g, b, int(255 * cl(a)))


def kar_renk(h1, h2, p):
    a, b = _rgb(h1), _rgb(h2)
    return '#%02X%02X%02X' % tuple(int(round(lp(x, y, cl(p)))) for x, y in zip(a, b))


def by(h, a=1.0, bulan=0, mod=None, shader=None):
    p = skia.Paint(AntiAlias=True, Color=rk(h, a))
    if bulan:
        p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, bulan))
    if mod is not None:
        p.setBlendMode(mod)
    if shader is not None:
        p.setShader(shader)
        p.setAlphaf(cl(a))
    return p


def cz(h, kal, a=1.0, bulan=0, uc=True):
    p = by(h, a, bulan)
    p.setStyle(skia.Paint.kStroke_Style)
    p.setStrokeWidth(kal)
    if uc:
        p.setStrokeCap(skia.Paint.kRound_Cap)
        p.setStrokeJoin(skia.Paint.kRound_Join)
    return p


def dg(x0, y0, x1, y1, renkler, yer=None):
    """doğrusal geçiş; renkler: '#RRGGBB' ya da ('#RRGGBB', alfa)"""
    cs = [rk(*r) if isinstance(r, tuple) else rk(r) for r in renkler]
    return skia.GradientShader.MakeLinear([(x0, y0), (x1, y1)], cs, yer)


def rg(x, y, r, renkler, yer=None):
    cs = [rk(*k) if isinstance(k, tuple) else rk(k) for k in renkler]
    return skia.GradientShader.MakeRadial((x, y), max(0.1, r), cs, yer)


def isik(c, x, y, r, h=AMBER, a=0.5, mod=skia.BlendMode.kScreen, ry=None):
    """yumuşak ışık halesi"""
    if a <= 0.003:
        return
    c.save()
    c.translate(x, y)
    if ry:
        c.scale(1, ry / r)
    sh = rg(0, 0, r, [(h, 1), (h, 0.45), (h, 0.13), (h, 0)], [0, 0.25, 0.6, 1])
    c.drawCircle(0, 0, r, by('#000000', a, mod=mod, shader=sh))
    c.restore()


@functools.lru_cache(4096)
def yl(d):
    """SVG yol metni (mutlak M L C Q Z) → Path"""
    p, tok, i, k = skia.Path(), re.findall(r'[MLCQZ]|-?\d*\.?\d+(?:e-?\d+)?', d), 0, 'M'
    adet = {'M': 2, 'L': 2, 'C': 6, 'Q': 4}
    while i < len(tok):
        if tok[i] in 'MLCQZ':
            k = tok[i]
            i += 1
            if k == 'Z':
                p.close()
                continue
        v = [float(x) for x in tok[i:i + adet[k]]]
        i += adet[k]
        {'M': p.moveTo, 'L': p.lineTo, 'C': p.cubicTo, 'Q': p.quadTo}[k](*v)
        if k == 'M':
            k = 'L'
    return p


def egri(pts, kapali=False):
    """noktalardan geçen yumuşak eğri (Catmull-Rom)"""
    p = skia.Path()
    n = len(pts)
    p.moveTo(*pts[0])
    rng = n if kapali else n - 1
    for i in range(rng):
        p0 = pts[(i - 1) % n] if (kapali or i > 0) else pts[0]
        p1, p2 = pts[i], pts[(i + 1) % n]
        p3 = pts[(i + 2) % n] if (kapali or i + 2 < n) else p2
        p.cubicTo(p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6,
                  p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6, p2[0], p2[1])
    if kapali:
        p.close()
    return p


class _Kon:
    def __init__(self, c, x=0, y=0, s=1.0, a=0.0, sx=None):
        self.c, self.m = c, (x, y, s, a, sx)

    def __enter__(self):
        x, y, s, a, sx = self.m
        self.c.save()
        self.c.translate(x, y)
        if a:
            self.c.rotate(a)
        self.c.scale(sx if sx is not None else s, s)
        return self.c

    def __exit__(self, *_):
        self.c.restore()


def kon(c, x=0, y=0, s=1.0, a=0.0, sx=None):
    """with kon(c, x, y, ölçek, açı): yerel koordinatlar"""
    return _Kon(c, x, y, s, a, sx)


class katman:
    """with katman(c, alfa, bulan=…): grubu tek parça karıştır / bulanıklaştır"""

    def __init__(self, c, a=1.0, bulan=0, mod=None, filtre=None):
        self.c = c
        self.p = skia.Paint(AntiAlias=True)
        self.p.setAlphaf(cl(a))
        if bulan:
            self.p.setImageFilter(skia.ImageFilters.Blur(bulan, bulan))
        if mod is not None:
            self.p.setBlendMode(mod)
        if filtre is not None:
            self.p.setColorFilter(filtre)

    def __enter__(self):
        self.c.saveLayer(None, self.p)
        return self.c

    def __exit__(self, *_):
        self.c.restore()


def kamera(c, x, y, z, a=0.0):
    """sahne koordinatında (x, y) noktasını ekran ortasına getirir, z kat yaklaşır"""
    c.translate(W / 2, H / 2)
    if a:
        c.rotate(a)
    c.scale(z, z)
    c.translate(-x, -y)


# ------------------------------------------------------------------ doku
@functools.lru_cache(8)
def _gurultu(boy, tohum, yumusak=0):
    r = np.random.default_rng(tohum)
    a = r.normal(128, 46, (boy, boy))
    if yumusak:
        F = np.fft.rfft2(a)
        fy = np.fft.fftfreq(boy)[:, None]
        fx = np.fft.rfftfreq(boy)[None, :]
        F *= np.exp(-(fx ** 2 + fy ** 2) * (yumusak * 9) ** 2)
        a = np.fft.irfft2(F, s=(boy, boy))
        a = (a - a.mean()) / (a.std() + 1e-6) * 46 + 128
    a = np.clip(a, 0, 255).astype(np.uint8)
    rgba = np.dstack([a, a, a, np.full_like(a, 255)])
    return skia.Image.fromarray(rgba.copy(), colorType=skia.kRGBA_8888_ColorType)


def gren(c, kare, a=0.10):
    im = _gurultu(512, 7)
    r = np.random.default_rng(kare // 2)
    dx, dy = int(r.integers(0, 512)), int(r.integers(0, 512))
    sh = im.makeShader(skia.TileMode.kRepeat, skia.TileMode.kRepeat, skia.SamplingOptions(), skia.Matrix.Translate(dx, dy))
    c.drawRect(skia.Rect(0, 0, W, H), by('#000000', a, mod=skia.BlendMode.kSoftLight, shader=sh))


def kagit(c, rect, a=0.25, olcek=2.0, yum_=2, mod=skia.BlendMode.kSoftLight):
    im = _gurultu(512, 11, yum_)
    sh = im.makeShader(skia.TileMode.kRepeat, skia.TileMode.kRepeat, skia.SamplingOptions(skia.FilterMode.kLinear),
                       skia.Matrix.Scale(olcek, olcek))
    c.drawRect(rect, by('#000000', a, mod=mod, shader=sh))


def vinyet(c, a=0.55, renk='#050814', y=0.46):
    sh = rg(W / 2, H * y, 1250, [(renk, 0), (renk, 0), (renk, 0.55), (renk, 1)], [0, 0.45, 0.8, 1])
    c.drawRect(skia.Rect(0, 0, W, H), by('#000000', a, shader=sh))


# ------------------------------------------------------------------ hava
def kar(c, t, n=150, ruzgar=40, hiz=1.0, a=0.9, tohum=1, buyuk=1.0, renk='#FFFFFF', yon=None):
    """üç derinlikte kar; yakın taneler büyük ve bulanık"""
    r = np.random.default_rng(tohum)
    X, Y, D, F = r.random(n), r.random(n), r.random(n), r.random(n) * 6.28
    for der, (lo, hi) in enumerate(((0, .55), (.55, .88), (.88, 1.01))):
        boya = by(renk, a * (.55, .85, .55)[der], bulan=(0.8, 1.4, 6)[der])
        for i in np.where((D >= lo) & (D < hi))[0]:
            v = (95, 170, 330)[der] * (0.75 + 0.5 * F[i] / 6.28) * hiz
            y = (Y[i] * 2100 + t * v) % 2100 - 90
            x = (X[i] * 1300 + ruzgar * t * (0.6, 1.0, 1.7)[der] + 22 * math.sin(t * 1.3 + F[i])) % 1300 - 110
            c.drawCircle(x, y, ((1.8, 3.2, 9)[der] + F[i] * (.2, .4, .9)[der]) * buyuk, boya)


def ucusan(c, t, n, ciz, tohum=3, hiz=120, ruzgar=80, y0=-60, y1=2000):
    """yaprak / taç yaprağı / köz gibi uçuşan parçalar; ciz(c, i) yerel çizer"""
    r = np.random.default_rng(tohum)
    for i in range(n):
        a, b, f, s = r.random(4)
        y = y0 + (b * (y1 - y0) + t * hiz * (.6 + .8 * f)) % (y1 - y0)
        x = (a * 1400 + ruzgar * t * (.5 + s) + 60 * math.sin(t * 1.1 + f * 6.28)) % 1400 - 160
        with kon(c, x, y, .6 + .9 * s, (t * 60 * (.4 + f) + f * 360) % 360):
            ciz(c, i)


# ------------------------------------------------------------------ örgü
def atki(c, orta, gen, koyu=0.0, sutun=9, oran=1.0, sacak=True, golge=0.35, kay=0.0, acik=0.0):
    """orta: [(x,y)] merkez çizgisi, gen: her noktada genişlik. Üzerine örgü ilmekleri çizer."""
    P = np.asarray(orta, float)
    G = np.asarray(gen, float) * np.ones(len(P))
    d = np.gradient(P, axis=0)
    L = np.hypot(d[:, 0], d[:, 1]) + 1e-6
    N = np.stack([-d[:, 1] / L, d[:, 0] / L], 1)
    sol, sag = P + N * G[:, None] / 2, P - N * G[:, None] / 2
    kn = skia.Path()
    kn.addPoly([skia.Point(*p) for p in np.concatenate([sol, sag[::-1]])], True)
    if golge:
        c.save()
        c.translate(0, 6 + G.max() * .03)
        c.drawPath(kn, by('#10142B', golge, bulan=3 + G.max() * .04))
        c.restore()
    ana = kar_renk(kar_renk(KIRMIZI, KIRMIZI_K, koyu), KIRMIZI_A, acik)
    c.drawPath(kn, by(ana))
    # ilmekler: yol boyunca genişliğe göre sıklaşan satırlar
    s = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(P, axis=0).T))])
    toplam = s[-1]
    sat, x = [], kay
    while x < toplam and len(sat) < 420:
        g = np.interp(x, s, G)
        sat.append(x)
        x += max(2.2, g / sutun * 0.92 * oran)
    sat = np.array(sat)
    if len(sat) > 2:
        px, py = np.interp(sat, s, P[:, 0]), np.interp(sat, s, P[:, 1])
        nx, ny = np.interp(sat, s, N[:, 0]), np.interp(sat, s, N[:, 1])
        gg = np.interp(sat, s, G)
        acik_y, koyu_y = skia.Path(), skia.Path()
        us = (np.arange(sutun) + .5) / sutun - .5
        yar = .5 / sutun
        for k in range(len(sat) - 1):
            if gg[k] < 10:
                continue
            for u in us:
                q = lambda kk, uu: (px[kk] + nx[kk] * gg[kk] * uu, py[kk] + ny[kk] * gg[kk] * uu)
                m = q(k + 1, u)
                l_, r_ = q(k, u - yar * .92), q(k, u + yar * .92)
                acik_y.moveTo(*l_)
                acik_y.lineTo(*m)
                koyu_y.moveTo(*r_)
                koyu_y.lineTo(*m)
        k = float(np.median(gg)) / sutun
        c.save()
        c.clipPath(kn, True)
        c.drawPath(koyu_y, cz(KIRMIZI_K, max(1, k * .22), .55 + .2 * koyu))
        c.drawPath(acik_y, cz(KIRMIZI_A, max(1, k * .30), .55 * (1 - .6 * koyu)))
        # yanlarda gölge: hafif kabarıklık
        for yan in (sol, sag):
            yy = skia.Path()
            yy.addPoly([skia.Point(*p) for p in yan], False)
            c.drawPath(yy, cz('#4A0716', float(np.median(G)) * .16, .40, bulan=float(np.median(G)) * .05 + .5))
        c.restore()
    if sacak:
        u, n = P[-1], N[-1]
        yon = (P[-1] - P[-2]) / (np.hypot(*(P[-1] - P[-2])) + 1e-6)
        for k in np.linspace(-.46, .46, 11):
            a = u + n * G[-1] * k
            b = a + yon * G[-1] * .30 + n * G[-1] * .02 * math.sin(k * 40)
            c.drawLine(a[0], a[1], b[0], b[1], cz(ana, max(1.2, G[-1] * .05)))
    return kn


# ------------------------------------------------------------------ yazı
@functools.lru_cache(32)
def _yuz(ad):
    return skia.Typeface.MakeFromFile(os.path.join(FONT, ad))


YZ = dict(kalin='Fraunces-Bold.ttf', siyah='Fraunces-Black.ttf', egik='Fraunces-SemiItalic.ttf', el='Caveat-Semi.ttf',
          daktilo='CourierPrime-Regular.ttf', sans='Poppins-Medium.ttf', sansb='Poppins-Bold.ttf', anton='Anton-Regular.ttf')


@functools.lru_cache(256)
def fnt(ad, boy):
    f = skia.Font(_yuz(YZ[ad]), boy)
    f.setEdging(skia.Font.Edging.kAntiAlias)
    f.setSubpixel(True)
    return f


def gen(metin, ad, boy):
    return fnt(ad, boy).measureText(metin)


def yaz(c, metin, x, y, ad='kalin', boy=60, renk='#FFFFFF', a=1.0, hiza='orta', golge=0.0, aralik=0):
    """y: taban çizgisi"""
    f = fnt(ad, boy)
    if aralik:
        g = sum(f.measureText(k) + aralik for k in metin) - aralik
    else:
        g = f.measureText(metin)
    x0 = x - g / 2 if hiza == 'orta' else x - g if hiza == 'sag' else x
    if golge:
        for bl, al in ((boy * .22, .55), (boy * .05, .6)):
            pb = by('#04060F', golge * al * a, bulan=bl)
            if aralik:
                xx = x0
                for k in metin:
                    c.drawString(k, xx, y + boy * .05, f, pb)
                    xx += f.measureText(k) + aralik
            else:
                c.drawString(metin, x0, y + boy * .05, f, pb)
    if aralik:
        xx = x0
        for k in metin:
            c.drawString(k, xx, y, f, by(renk, a))
            xx += f.measureText(k) + aralik
    else:
        c.drawString(metin, x0, y, f, by(renk, a))
    return g
