"""Kıssa videoları için yatay sahne parçaları (Skia): gök, deniz, çöl, kaya, gemi, serçe, balık, şehir, duvar, hazine, topaç…
Kural: peygamberler ve Hızır çizilmez. İnsan figürleri yalnızca halktan kişilerdir ve yüzleri işlenmez."""
import math

import numpy as np
import skia

from .cizim import by, cz, dg, rg, yl, kon, kar_renk, lp, cl, katman, egri, isik, yaz, ar, yum, gen, cik, gir, _gurultu, _rgb

W, H = 1920, 1080
EKRAN = skia.BlendMode.kScreen
_ONB = {}


def resim(anahtar, w, h, ciz):
    """değişmeyen katmanı bir kez çizip saklar"""
    if anahtar not in _ONB:
        if len(_ONB) > 60:
            _ONB.pop(next(iter(_ONB)))
        s = skia.Surface.MakeRasterN32Premul(int(w), int(h))
        s.getCanvas().clear(0)
        ciz(s.getCanvas())
        _ONB[anahtar] = s.makeImageSnapshot()
    return _ONB[anahtar]


def koy(c, im, x, y, a=1.0, s=1.0):
    p = skia.Paint(AntiAlias=True)
    p.setAlphaf(cl(a))
    c.drawImageRect(im, skia.Rect.MakeXYWH(x, y, im.width() * s, im.height() * s), skia.SamplingOptions(skia.FilterMode.kLinear), p)


def doku(c, rect, a=.3, olcek=2.0, tohum=11, yumusak=2):
    im = _gurultu(512, tohum, yumusak)
    sh = im.makeShader(skia.TileMode.kRepeat, skia.TileMode.kRepeat, skia.SamplingOptions(skia.FilterMode.kLinear), skia.Matrix.Scale(olcek, olcek))
    c.drawRect(rect, by('#000000', a, mod=skia.BlendMode.kSoftLight, shader=sh))


# ------------------------------------------------------------------ gök
def gok(c, renk, yer=None, y1=H):
    c.drawRect(skia.Rect(0, 0, W, H), by('#000', 1, shader=dg(0, 0, 0, y1, list(renk), yer)))


def yildizlar(c, t, a=1.0, n=170, y1=760, tohum=5):
    r = np.random.default_rng(tohum)
    X, Y, S, F = r.random(n) * W, r.random(n) ** 1.3 * y1, r.random(n), r.random(n) * 6.28
    for i in range(n):
        g = a * (.35 + .65 * S[i]) * (.65 + .35 * math.sin(t * (1 + 2 * S[i]) + F[i])) * (1 - .6 * Y[i] / y1)
        q = .9 + 2.1 * S[i] ** 4
        c.drawCircle(X[i], Y[i], q, by('#FFF4DC', g))
        if S[i] > .93:
            c.drawCircle(X[i], Y[i], q * 5, by('#BFD2FF', g * .25, bulan=6))


def gunes(c, x, y, r=70, renk='#FFE2A0', hale='#FFB25A', a=1.0):
    isik(c, x, y, r * 9, hale, .55 * a)
    isik(c, x, y, r * 3.2, renk, .75 * a)
    c.drawCircle(x, y, r, by(renk, a, bulan=1.5))


def ay(c, x, y, r=46, a=1.0, hilal=.55):
    isik(c, x, y, r * 8, '#9DB8FF', .30 * a)
    p = skia.Path()
    p.addCircle(x, y, r)
    q = skia.Path()
    q.addCircle(x + r * hilal, y - r * .18, r * .92)
    c.drawPath(skia.Op(p, q, skia.kDifference_PathOp), by('#F7F1DC', a))


def _bulut_resmi(tohum):
    def ciz(c):
        r = np.random.default_rng(tohum)
        with katman(c, 1, bulan=13):
            for k in range(16):
                u = r.random()
                q = 34 + 60 * math.sin(math.pi * u) * (.6 + .6 * r.random())
                c.drawCircle(110 + 580 * u, 190 - q * .55, q, by('#FFFFFF', .9))
            c.drawOval(skia.Rect(60, 168, 740, 214), by('#FFFFFF', .8))
    return resim(('bulut', tohum), 800, 260, ciz)


def bulutlar(c, t, renk='#FFFFFF', a=.5, n=5, y0=80, y1=380, tohum=1, hiz=7, olcek=1.0):
    r = np.random.default_rng(tohum + 40)
    f = skia.ColorFilters.Blend(skia.Color(*_rgb(renk)), skia.BlendMode.kSrcIn)
    for i in range(n):
        x, y, s, q = r.random(4)
        o = (.55 + .9 * s) * olcek
        im = _bulut_resmi(int(q * 5))
        xx = (x * 2900 + t * hiz * (.5 + s)) % 2900 - 700
        p = skia.Paint(AntiAlias=True, ColorFilter=f)
        p.setAlphaf(cl(a * (.5 + .5 * q)))
        yy = y0 + (y1 - y0) * y
        c.drawImageRect(im, skia.Rect.MakeXYWH(xx, yy, 800 * o, 260 * o), skia.SamplingOptions(skia.FilterMode.kLinear), p)


def _sirt(tohum, n, puruz):
    r = np.random.default_rng(tohum)
    x = np.linspace(0, 1, n)
    y = np.zeros(n)
    for k in range(1, 7):
        y += np.sin(x * 6.28 * (1.3 * k ** 1.35) + r.random() * 6.28) * puruz ** (k - 1)
    y -= y.min()
    return y / y.max()


def daglar(c, y, yuk, renk, alt=None, tohum=1, kay=0.0, puruz=.62, taban=H, n=90, isiklik=None):
    """uzak dağ / kum tepesi sırtı; kay: yatay kaydırma (px)"""
    s = _sirt(tohum, n, puruz)
    X = np.linspace(-400, W + 400, n) - kay
    p = skia.Path()
    p.moveTo(X[0], taban)
    for a, b in zip(X, y - s * yuk):
        p.lineTo(float(a), float(b))
    p.lineTo(X[-1], taban)
    p.close()
    c.drawPath(p, by('#000', 1, shader=dg(0, y - yuk, 0, y + 160, [renk, alt or renk])))
    if isiklik:
        q = skia.Path()
        q.moveTo(float(X[0]), float(y - s[0] * yuk))
        for a, b in zip(X[1:], (y - s * yuk)[1:]):
            q.lineTo(float(a), float(b))
        c.drawPath(q, cz(isiklik, 3, .45, bulan=1.2))


def kumul(c, y, yuk, renk, golge, tohum=1, kay=0.0, taban=H):
    """yumuşak kum tepesi: aydınlık sırt + gölgeli yamaç"""
    n = 40
    s = _sirt(tohum, n, .34)
    X = np.linspace(-500, W + 500, n) - kay
    Y = y - s * yuk
    P = [(float(a), float(b)) for a, b in zip(X, Y)]
    p = egri(P)
    p.lineTo(X[-1], taban)
    p.lineTo(X[0], taban)
    p.close()
    c.drawPath(p, by('#000', 1, shader=dg(0, y - yuk, 0, y + 260, [renk, golge])))
    c.save()
    c.clipPath(p, True)
    q = egri([(a - 60, b + 18 + 26 * math.sin(i * 1.7)) for i, (a, b) in enumerate(P)])
    c.drawPath(q, cz(kar_renk(renk, '#FFFFFF', .35), 16, .22, bulan=12))
    c.restore()


def zemin_isik(c, x, y, rx, ry, renk='#FFC670', a=.4):
    isik(c, x, y, rx, renk, a, ry=ry)


# ------------------------------------------------------------------ deniz
def deniz(c, t, y0, y1=H, ust='#2A5D78', alt='#071B2E', kat=9, gen_=1.0, hiz=1.0, parla=None, kopuk=.12, a=1.0, x0=-20, x1=W + 20):
    """katmanlı deniz. parla=(x, renk, güç): ışık yolu"""
    for k in range(kat):
        p = k / max(1, kat - 1)
        y = y0 + (y1 - y0) * p ** 1.45 * .92
        amp, lam = (1.6 + 15 * p) * gen_, 170 + 560 * p
        X = np.arange(x0, x1 + 30, 30.0)
        Y = y + amp * (np.sin(X / lam * 6.28 + t * hiz * (.7 + .5 * p) + k * 1.9) + .45 * np.sin(X / lam * 13.7 - t * hiz * .9 + k * 4.1))
        yol = skia.Path()
        yol.moveTo(float(X[0]), float(Y[0]))
        for u, v in zip(X[1:], Y[1:]):
            yol.lineTo(float(u), float(v))
        if kopuk and k:
            c.drawPath(yol, cz(kar_renk(ust, '#FFFFFF', .55), 1.5 + 3 * p, kopuk * (1 - .4 * p) * a))
        yol.lineTo(float(X[-1]), y1 + 40)
        yol.lineTo(float(X[0]), y1 + 40)
        yol.close()
        c.drawPath(yol, by(kar_renk(ust, alt, p), (1 if k == 0 else .80) * a))
    if parla:
        px, renk, g = parla
        r = np.random.default_rng(3)
        for i in range(80):
            p = r.random() ** .8
            f, u, w = r.random(3)
            y = y0 + (y1 - y0) * p
            x = px + (u - .5) * (70 + 560 * p)
            L = (14 + 90 * p) * (.5 + w)
            al = g * max(0, math.sin(t * (1.1 + 1.6 * f) + f * 30)) * (1 - .5 * abs(u - .5) * 2)
            if al > .02:
                c.drawLine(x - L / 2, y, x + L / 2, y, cz(renk, 1.5 + 5 * p, al))


def su_alti(c, t, ust='#1C6E86', alt='#04121F', huzme=.22):
    gok(c, [ust, kar_renk(ust, alt, .55), alt], [0, .45, 1])
    for i in range(7):
        x = 160 + i * 290 + 60 * math.sin(t * .35 + i * 2)
        p = skia.Path()
        g = 60 + 40 * math.sin(i * 1.7)
        p.addPoly([skia.Point(x, -20), skia.Point(x + g, -20), skia.Point(x + g + 330, H), skia.Point(x + 150, H)], True)
        c.drawPath(p, by('#000', huzme * (.6 + .4 * math.sin(t * .8 + i)), mod=EKRAN, bulan=22, shader=dg(0, 0, 0, H * .85, [('#A9F0F2', .8), ('#A9F0F2', 0)])))
    r = np.random.default_rng(4)
    for i in range(46):
        x, y, s, f = r.random(4)
        yy = (y * 1200 - t * (22 + 60 * s)) % 1200 - 40
        c.drawCircle(x * W + 14 * math.sin(t * 1.4 + f * 6), yy, 1.6 + 5 * s ** 3, by('#CFF7FA', .10 + .25 * s))


# ------------------------------------------------------------------ canlılar, eşyalar
def balik(c, t=0.0, renk='#E7A25B', karin='#F6DDB0', hiz=7):
    """merkezde, başı sağda, ~260 px"""
    k = math.sin(t * hiz)
    with kon(c, -108, 0, 1, 14 * k):
        c.drawPath(yl('M 8 0 C -26 -14 -56 -52 -84 -58 C -70 -28 -66 -10 -66 0 C -66 10 -70 28 -84 58 C -56 52 -26 14 8 0 Z'), by('#B8672F'))
        for a in (-28, -12, 12, 28):
            c.drawLine(-14, a * .15, -70, a * 1.35, cz('#8E4A20', 2.5, .55))
    c.drawPath(yl('M -30 -44 C 0 -92 44 -84 62 -46 Z'), by('#B8672F'))
    c.drawPath(yl('M -10 44 C 6 76 34 76 40 46 Z'), by('#B8672F'))
    g = yl('M -118 0 C -78 -56 20 -70 92 -34 C 118 -20 134 -6 140 4 C 128 18 104 34 74 44 C 10 66 -78 48 -118 0 Z')
    c.drawPath(g, by('#000', 1, shader=dg(0, -60, 0, 56, [kar_renk(renk, '#5B2B12', .35), renk, karin], [0, .5, 1])))
    c.save()
    c.clipPath(g, True)
    for i in range(9):
        for j in range(5):
            x, y = -96 + i * 19 + (j % 2) * 9, -40 + j * 19
            c.drawArc(skia.Rect.MakeXYWH(x, y, 20, 20), -70, 140, False, cz('#8E4A20', 2, .35))
    c.restore()
    c.drawPath(yl('M 72 -40 C 58 -14 58 18 76 42'), cz('#8E4A20', 4, .6))
    c.drawPath(egri([(18, 6), (-14, 20 + 6 * k), (-34, 14 + 10 * k)]), cz('#B8672F', 13, .9))
    c.drawCircle(102, -10, 10, by('#FFF6E0'))
    c.drawCircle(104, -10, 5.5, by('#1B120C'))
    c.drawPath(yl('M 134 8 C 124 10 116 12 110 16'), cz('#8E4A20', 3, .7))


def sepet(c, on=True, renk='#B98A4E'):
    """hasır sepet, ağzı yukarıda; genişlik ~420. on=False yalnız arka ağız"""
    if not on:
        c.drawOval(skia.Rect(-205, -46, 205, 46), by('#3A2413'))
        c.drawOval(skia.Rect(-205, -46, 205, 46), cz(kar_renk(renk, '#3A2413', .35), 20))
        c.drawPath(yl('M -190 -10 C -170 -300 170 -300 190 -10'), cz(kar_renk(renk, '#3A2413', .3), 17))
        return
    g = yl('M -205 0 C -198 90 -176 170 -150 214 C -70 238 70 238 150 214 C 176 170 198 90 205 0 C 150 58 -150 58 -205 0 Z')
    c.drawPath(g, by('#000', 1, shader=dg(-205, 0, 205, 0, [kar_renk(renk, '#3A2413', .5), renk, kar_renk(renk, '#FFE2B0', .25), kar_renk(renk, '#3A2413', .55)], [0, .3, .6, 1])))
    c.save()
    c.clipPath(g, True)
    for j in range(9):
        y = 22 + j * 27
        for i in range(-9, 10):
            x = i * 25 + (j % 2) * 12
            c.drawArc(skia.Rect.MakeXYWH(x - 13, y - 6 + 38 * (1 - (x / 215) ** 2) * .9, 26, 20), 180, 180, False, cz('#5C3A1C', 4.5, .55))
    c.restore()
    c.drawPath(yl('M -205 0 C -150 58 150 58 205 0'), cz(kar_renk(renk, '#FFE2B0', .2), 20))
    for i in range(-12, 13):
        x = i * 16.6
        yy = 42 * (1 - (x / 208) ** 2)
        c.drawLine(x - 5, yy - 8, x + 5, yy + 9, cz('#5C3A1C', 3.5, .5))


def serce(c, t=0.0, kanat=0.0, eg=0.0):
    """serçe, gagası sağda, ~120 px; ayakları (0, 40). kanat: 0 kapalı, 1 uçuş; eg: öne eğilme derecesi"""
    c.drawLine(-6, 22, -8, 42, cz('#6E4A32', 3.5))
    c.drawLine(8, 22, 8, 42, cz('#6E4A32', 3.5))
    with kon(c, 0, 26, 1, eg):
        c.translate(0, -26)
        c.drawPath(yl('M -38 4 L -88 -8 L -84 10 L -36 16 Z'), by('#4E3423'))
        c.drawPath(yl('M -46 6 C -40 -30 0 -40 30 -34 C 50 -30 52 -4 36 14 C 20 32 -28 32 -46 6 Z'),
                   by('#000', 1, shader=dg(0, -36, 0, 30, ['#9A6A42', '#C49A6C', '#EFE0C4'])))
        c.drawCircle(36, -36, 23, by('#8A5A36'))
        c.drawPath(yl('M 24 -28 C 32 -16 50 -18 56 -30 C 48 -34 34 -36 24 -28 Z'), by('#EFE0C4'))
        c.drawPath(yl('M 40 -22 C 46 -14 54 -16 58 -26 Z'), by('#2E1E14'))
        c.drawPath(yl('M 56 -40 L 78 -33 L 56 -27 Z'), by('#3B2A1E'))
        c.drawCircle(44, -39, 3.8, by('#120C08'))
        c.drawCircle(45.2, -40.2, 1.3, by('#FFFFFF'))
        if kanat > .02:
            f = math.sin(t * 34)
            for on in (0, 1):
                with kon(c, -4 + 8 * on, -20, 1, -8 + 6 * on, None):
                    c.scale(1, (f if on else f * .9) * kanat + .02)
                    c.drawPath(yl('M -20 0 C -40 -50 -60 -96 -96 -118 C -60 -118 -10 -90 24 -8 Z'), by('#6E4A32' if on else '#523523'))
        else:
            c.drawPath(yl('M -40 2 C -26 -22 4 -26 22 -14 C 14 10 -14 20 -58 14 Z'), by('#6E4A32'))
            for i in range(3):
                c.drawLine(-44 + i * 10, 8 - i * 3, 2 + i * 6, -6 - i * 3, cz('#3F2A1C', 2.5, .6))


def topac(c, aci=0.0, eg=0.0):
    """ahşap topaç; ucu (0, 0), yüksekliği ~190. aci: dönme (rad), eg: devrilme derecesi"""
    with kon(c, 0, 0, 1, eg):
        c.drawPath(yl('M 0 0 C -10 -18 -78 -58 -80 -100 C -80 -128 -44 -140 0 -140 C 44 -140 80 -128 80 -100 C 78 -58 10 -18 0 0 Z'),
                   by('#000', 1, shader=dg(-80, 0, 80, 0, ['#7A3D1C', '#D98B45', '#F2BE7B', '#8A4720'], [0, .35, .55, 1])))
        c.save()
        c.clipPath(yl('M 0 0 C -10 -18 -78 -58 -80 -100 C -80 -128 -44 -140 0 -140 C 44 -140 80 -128 80 -100 C 78 -58 10 -18 0 0 Z'), True)
        for j, (y, h, r) in enumerate(((-118, 13, '#C8392F'), (-90, 9, '#1F7A78'), (-64, 7, '#F6E2B6'))):
            c.drawRect(skia.Rect(-90, y, 90, y + h), by(r, .9))
        for i in range(5):
            x = 84 * math.sin(aci + i * 1.2566)
            if math.cos(aci + i * 1.2566) > 0:
                c.drawLine(x, -140, x * .2, 0, cz('#5A2A12', 5, .45))
        c.restore()
        c.drawOval(skia.Rect(-80, -152, 80, -128), by('#E9AE67'))
        c.drawOval(skia.Rect(-80, -152, 80, -128), cz('#8A4720', 3, .7))
        c.drawRoundRect(skia.Rect(-11, -196, 11, -140), 7, 7, by('#8A4720'))
        c.drawCircle(0, -194, 14, by('#C8392F'))


def insan(c, renk='#6E4A5E', bas='ortu', basrenk='#E8D9BE', kol=0.0, s=1.0, ten='#A8734A', oturan=False, yon=1):
    """halktan bir figür: arkadan/uzaktan, yüzsüz. Ayak (0,0), boy ~200"""
    with kon(c, 0, 0, s, 0, s * yon):
        koyu = kar_renk(renk, '#140C18', .45)
        if oturan:
            g = yl('M -62 0 C -66 -34 -50 -52 -36 -62 C -34 -96 -22 -112 0 -112 C 22 -112 34 -96 36 -62 C 50 -52 66 -34 62 0 Z')
            by_ = -134
        else:
            g = yl('M -40 0 C -40 -60 -36 -120 -26 -142 C -16 -156 16 -156 26 -142 C 36 -120 40 -60 40 0 Z')
            by_ = -176
        if kol > .01 and not oturan:
            with kon(c, 20, -138, 1, -150 * kol):
                c.drawRoundRect(skia.Rect(-9, 0, 9, 74), 9, 9, by(koyu))
                c.drawCircle(0, 78, 9, by(ten))
        c.drawPath(g, by('#000', 1, shader=dg(-42, 0, 42, 0, [koyu, renk, kar_renk(renk, '#FFFFFF', .12)], [0, .55, 1])))
        c.drawLine(4, by_ + 30, 8, -6, cz(koyu, 4, .5))
        c.drawCircle(0, by_, 23, by(ten))
        if bas == 'ortu':
            c.drawPath(yl(f'M -25 {by_ + 6} C -30 {by_ - 34} 30 {by_ - 34} 25 {by_ + 6} C 30 {by_ + 34} 20 {by_ + 46} 0 {by_ + 44} C -20 {by_ + 46} -30 {by_ + 34} -25 {by_ + 6} Z'), by(basrenk))
        elif bas == 'sarik':
            c.drawPath(yl(f'M -26 {by_ - 2} C -34 {by_ - 34} 34 {by_ - 34} 26 {by_ - 2} C 12 {by_ + 6} -12 {by_ + 6} -26 {by_ - 2} Z'), by(basrenk))
            c.drawLine(-22, by_ - 6, 20, by_ - 20, cz(kar_renk(basrenk, '#6B5A40', .5), 3, .6))
        else:
            c.drawPath(yl(f'M -24 {by_ + 4} C -28 {by_ - 32} 28 {by_ - 32} 24 {by_ + 4} C 14 {by_ - 8} -14 {by_ - 8} -24 {by_ + 4} Z'), by('#2B1C14'))


def asa(c, boy=420, isikli=1.0):
    """yere saplanmış çoban asası; dibi (0,0)"""
    c.drawPath(egri([(0, 0), (5, -boy * .35), (-4, -boy * .7), (6, -boy * .92)]), cz('#4A2E1A', 17))
    c.drawPath(egri([(0, 0), (5, -boy * .35), (-4, -boy * .7), (6, -boy * .92)]), cz('#A87643', 7, .8 * isikli))
    c.drawPath(egri([(6, -boy * .92), (4, -boy), (-26, -boy * 1.06), (-52, -boy * .99), (-50, -boy * .92)]), cz('#4A2E1A', 17))
    c.drawPath(egri([(6, -boy * .92), (4, -boy), (-26, -boy * 1.06), (-52, -boy * .99)]), cz('#A87643', 6, .8 * isikli))


def ayak_izi(c, sol=True, renk='#6B4526', a=.6):
    """tek iz, yönü yukarı; ~60 px"""
    s = -1 if sol else 1
    with kon(c, 0, 0, 1, 0, s):
        c.drawPath(yl('M -11 -26 C -16 -8 -10 6 -9 18 C -8 34 12 34 12 18 C 12 4 18 -6 15 -24 C 12 -38 -8 -40 -11 -26 Z'), by(renk, a))
        for i, (x, y, r) in enumerate(((-9, -41, 4), (-1, -45, 4.4), (7, -44, 4.8), (16, -39, 6))):
            c.drawCircle(x, y, r, by(renk, a))


# ------------------------------------------------------------------ gemi
def gemi(c, t=0.0, delik=0.0, yama=0.0, yelken='#EADBB8', govde='#7B4B2A', serit='#C8963F', dolgun=1.0, insanlar=None, bayrak='#C8392F', tac=False, su=0.0,
         yelken_ac=1.0):
    """yandan ahşap gemi; su hattı y=0, boyu ~1000 (x: -500…500), direk ~ -640. delik: 0..1 sökülen tahta; yama: 0..1 çivilenen tahta"""
    koyu = kar_renk(govde, '#1A0E08', .55)
    # direk, halatlar
    for x in (-330, -170, 190, 350):
        c.drawLine(10, -610, x, -128, cz('#2B1B12', 3, .55))
    c.drawPath(yl('M 0 -100 L 4 -640 L 18 -640 L 26 -100 Z'), by('#000', 1, shader=dg(0, 0, 26, 0, ['#3E2616', '#8A5B36'])))
    fl = math.sin(t * 5) * 7
    c.drawPath(egri([(11, -640), (46, -650 + fl), (84, -634 - fl), (120, -644 + fl)]), cz(bayrak, 17))
    # yelken
    if yelken_ac > .03:
        b = 60 * dolgun * (1 + .06 * math.sin(t * 1.3))
        y1 = lp(-590, -190, yelken_ac)
        P = skia.Path()
        P.moveTo(-250, -590)
        P.lineTo(270, -590)
        P.cubicTo(270 + b * 1.3, lp(-590, y1, .4), 262 + b, lp(-590, y1, .75), 236, y1)
        P.cubicTo(110, y1 + 34, -110, y1 + 34, -222, y1)
        P.cubicTo(-226 + b, lp(-590, y1, .75), -230 + b * 1.1, lp(-590, y1, .4), -250, -590)
        P.close()
        c.drawPath(P, by('#000', 1, shader=dg(-250, 0, 330, 0, [kar_renk(yelken, '#5C4526', .42), yelken, kar_renk(yelken, '#FFFFFF', .35), kar_renk(yelken, '#5C4526', .25)], [0, .4, .7, 1])))
        c.save()
        c.clipPath(P, True)
        for i in range(-4, 6):
            c.drawPath(egri([(i * 58, -600), (i * 58 + b * .9, lp(-590, y1, .5)), (i * 55, y1 + 40)]), cz('#7A6238', 2.5, .28))
        for q in (.33, .66):
            yy = lp(-590, y1, q)
            c.drawPath(egri([(-280, yy), (0, yy + 26), (330, yy)]), cz('#7A6238', 3, .25))
        if tac:
            with kon(c, 40, lp(-590, y1, .48), 1.5):
                c.drawPath(yl('M -70 40 L -84 -34 L -40 4 L 0 -56 L 40 4 L 84 -34 L 70 40 Z'), by('#E3B34C', .95))
                c.drawRect(skia.Rect(-70, 48, 70, 62), by('#E3B34C', .95))
        c.restore()
    c.drawLine(-272, -592, 292, -592, cz('#3E2616', 15))
    # insanlar güvertede
    if insanlar:
        insanlar(c)
    # gövde
    g = yl('M -500 -178 C -470 -150 -440 -132 -400 -122 L 380 -122 C 430 -134 474 -160 520 -214 C 516 -100 450 10 350 52 C 200 84 -240 84 -370 46 C -450 10 -492 -80 -500 -178 Z')
    c.drawPath(g, by('#000', 1, shader=dg(0, -180, 0, 80, [kar_renk(govde, '#FFD9A0', .22), govde, koyu], [0, .45, 1])))
    c.save()
    c.clipPath(g, True)
    for j in range(8):
        y = -112 + j * 24
        c.drawPath(egri([(-520, y - 40), (-250, y), (200, y), (560, y - 62)]), cz(koyu, 3.5, .8))
        c.drawPath(egri([(-520, y - 36), (-250, y + 4), (200, y + 4), (560, y - 58)]), cz('#FFD9A0', 1.6, .14))
    r = np.random.default_rng(2)
    for i in range(42):
        x, j = r.random() * 900 - 440, int(r.integers(0, 7))
        c.drawLine(x, -110 + j * 24, x, -90 + j * 24, cz(koyu, 2.5, .6))
    doku(c, skia.Rect(-520, -230, 540, 90), .22, 1.2)
    c.restore()
    c.drawPath(egri([(-500, -178), (-400, -128), (-150, -120), (200, -120), (390, -126), (520, -214)]), cz(koyu, 22))
    c.drawPath(egri([(-500, -182), (-400, -132), (-150, -124), (200, -124), (390, -130), (520, -218)]), cz(serit, 7, .9))
    c.drawPath(egri([(520, -214), (546, -250), (538, -282), (512, -280)]), cz(koyu, 20))
    # delik + sökülen tahta
    if delik > .01 or yama > .01:
        with kon(c, 120, -38):
            d = cl(delik * 1.6)
            if delik > .01:
                p = yl('M -74 -24 L -48 -30 L -20 -22 L 12 -31 L 44 -24 L 78 -28 L 70 2 L 82 22 L 40 26 L 8 20 L -26 29 L -60 22 L -84 26 L -68 0 Z')
                with kon(c, 0, 0, max(.05, d)):
                    c.drawPath(p, by('#0A0504'))
                    c.drawPath(p, cz('#C98F55', 5, .8))
                    c.drawPath(yl('M -40 -22 L -30 -6 L -22 -22 M 30 22 L 36 4 L 46 24'), cz('#C98F55', 4, .7))
            if yama > .01:
                for j, (y, a) in enumerate(((-14, -4), (12, 3))):
                    q = cl(yama * 2 - j)
                    if q > 0:
                        with kon(c, 0, y - 160 * (1 - cik(q)), 1, a):
                            c.drawRoundRect(skia.Rect(-104, -14, 104, 14), 3, 3, by('#D8A469', cl(q * 3)))
                            c.drawRoundRect(skia.Rect(-104, -14, 104, 14), 3, 3, cz('#6B4120', 3, .8 * cl(q * 3)))
                            for x in (-88, 88):
                                c.drawCircle(x, 0, 4, by('#3B2A1E', cl(q * 3)))
    if su > .01:
        for i in range(-7, 8):
            c.drawOval(skia.Rect.MakeXYWH(i * 66 - 46, 34 + 6 * math.sin(t * 2 + i), 92, 22), by('#E9F6F4', .20 * su, bulan=6))


# ------------------------------------------------------------------ şehir
def ev(c, w=260, h=240, renk='#C99A66', kapi=1.0, pencere=1.0, kubbe=False, tohum=1, gece=.0):
    """kerpiç ev, tabanı (0,0) ortada. kapi: 1 kapalı, 0 açık (içeriden ışık)"""
    r = np.random.default_rng(tohum)
    ust = kar_renk(renk, '#FFE9C4', .22)
    a_, k_ = kar_renk(renk, '#1B1530', gece), kar_renk(kar_renk(renk, '#3A2030', .45), '#0E0B1C', gece)
    if kubbe:
        c.drawPath(yl(f'M {-w * .34} {-h + 4} C {-w * .36} {-h - w * .42} {w * .36} {-h - w * .42} {w * .34} {-h + 4} Z'), by('#000', 1, shader=dg(-w * .34, 0, w * .34, 0, [k_, a_, kar_renk(ust, '#1B1530', gece)])))
    c.drawRect(skia.Rect(-w / 2, -h, w / 2, 0), by('#000', 1, shader=dg(-w / 2, 0, w / 2, 0, [k_, a_, kar_renk(ust, '#1B1530', gece)], [0, .35, 1])))
    c.drawRect(skia.Rect(-w / 2 - 8, -h - 12, w / 2 + 8, -h + 8), by(kar_renk(a_, '#FFFFFF', .10)))
    for i in range(int(w / 46)):
        c.drawCircle(-w / 2 + 24 + i * 46, -h + 26, 5, by(k_, .9))
    doku(c, skia.Rect(-w / 2, -h, w / 2, 0), .20, 1.0, tohum=11)
    kw, kh = 74, 124
    kx = -w * .18 if tohum % 2 else w * .16
    kapi_yol = yl(f'M {kx - kw / 2} 0 L {kx - kw / 2} {-kh + 34} C {kx - kw / 2} {-kh - 12} {kx + kw / 2} {-kh - 12} {kx + kw / 2} {-kh + 34} L {kx + kw / 2} 0 Z')
    c.drawPath(kapi_yol, by('#FFC46B'))
    c.drawPath(kapi_yol, by('#000', 1, shader=dg(0, -kh, 0, 0, ['#FFDf9A', '#E08A3C'])))
    if kapi < .98:
        isik(c, kx, -kh * .45, 190, '#FFB552', .55 * (1 - kapi))
    c.save()
    c.clipPath(kapi_yol, True)
    gw = kw * cl(kapi)
    c.drawRect(skia.Rect(kx - kw / 2, -kh - 12, kx - kw / 2 + gw, 2), by('#4A2C1A'))
    for i in range(4):
        x = kx - kw / 2 + gw * (i + .5) / 4
        c.drawLine(x, -kh - 10, x, 0, cz('#2B180D', 3, .7))
    if kapi > .9:
        c.drawCircle(kx + kw * .28, -kh * .42, 5, by('#C8963F'))
    c.restore()
    c.drawPath(kapi_yol, cz(k_, 7))
    px = w * .22 if tohum % 2 else -w * .24
    for q in range(1 if h < 260 else 2):
        yy = -h * (.62 if h < 260 else .46 + .30 * q)
        rr = skia.Rect(px - 22, yy - 30, px + 22, yy + 26)
        c.drawRoundRect(rr, 20, 20, by(kar_renk('#1C1220', '#FFC46B', pencere)))
        if pencere > .1:
            isik(c, px, yy, 90, '#FFB552', .40 * pencere)
        c.drawRoundRect(rr, 20, 20, cz(k_, 5))
        c.drawLine(px, yy - 30, px, yy + 26, cz(k_, 4))


def hurma(c, boy=330, t=0.0, renk='#2F5B3A', tohum=1):
    r = np.random.default_rng(tohum)
    c.drawPath(egri([(0, 0), (10, -boy * .4), (-6, -boy * .75), (8, -boy)]), cz('#5C3B22', 20))
    for i in range(9):
        c.drawLine(-9 + 4 * math.sin(i), -boy * (i + 1) / 10, 11, -boy * (i + 1) / 10 - 6, cz('#3B2415', 3, .6))
    for i in range(11):
        a = -math.pi * (i / 10) + .10 * math.sin(t * 1.1 + i)
        L = 130 + 40 * r.random()
        x, y = 8 + L * math.cos(a), -boy + L * .55 * math.sin(a) + 34 * abs(math.cos(a))
        p = skia.Path()
        p.moveTo(8, -boy)
        p.quadTo(8 + L * .55 * math.cos(a), -boy + L * .80 * math.sin(a) - 14, x, y)
        p.quadTo(8 + L * .5 * math.cos(a), -boy + L * .50 * math.sin(a) + 12, 8, -boy)
        c.drawPath(p, by(kar_renk(renk, '#9CC47A', .25 * r.random())))


def duvar(c, eg=0.0, catlak=1.0, w=520, h=330, renk='#B98658', dolgu=1.0, tohum=4, tas=None):
    """taş duvar; tabanı (0,0) ortada. eg: eğilme derecesi, catlak: 0 sağlam, 1 yıkılmak üzere"""
    r = np.random.default_rng(tohum)
    sat, sh = 9, h / 9
    c.save()
    for j in range(sat):
        p = (j + .5) / sat
        kay = math.tan(math.radians(eg)) * h * p ** 1.6
        x = -w / 2 - (sh * .8 if j % 2 else 0)
        while x < w / 2:
            tw = sh * (1.5 + .9 * r.random())
            q, z, f = r.random(3)
            x0, x1 = max(x, -w / 2), min(x + tw, w / 2)
            eksik = catlak > .3 and j >= sat - 2 and q < .38 * catlak
            if x1 - x0 > 10 and not eksik:
                oy = catlak * (z - .5) * 9
                with kon(c, (x0 + x1) / 2 + kay + catlak * (f - .5) * 12, -(j + .5) * sh + oy, 1, eg * .75 * p + catlak * (q - .5) * 7):
                    rr = skia.Rect(-(x1 - x0) / 2 + 2, -sh / 2 + 2, (x1 - x0) / 2 - 2, sh / 2 - 2)
                    a = kar_renk(kar_renk(renk, '#6B4630', z * .5), '#EBC793', f * .30)
                    c.drawRoundRect(rr, 6, 6, by('#000', 1, shader=dg(0, -sh / 2, 0, sh / 2, [kar_renk(a, '#FFE9C4', .28), a, kar_renk(a, '#2B1810', .35)], [0, .4, 1])))
            x += tw
    if catlak > .05:
        c.drawPath(egri([(40 + math.tan(math.radians(eg)) * h * .8, -h * .96), (10, -h * .7), (46, -h * .5), (4, -h * .28), (30, -h * .05)]), cz('#1E100A', 9 * catlak, .85))
    c.restore()


def sandik(c, acik=0.0, isikl=1.0, t=0.0):
    """hazine sandığı; tabanı (0,0) ortada, ~230x150"""
    if isikl > .02:
        isik(c, 0, -90, 430, '#FFC95C', .55 * isikl)
    if acik > .02:
        with kon(c, 0, -92, 1):
            c.drawPath(yl('M -104 0 C -104 -92 104 -92 104 0 Z'), by('#3A2012'))
        for i in range(16):
            x = -84 + i * 11.2
            c.drawCircle(x, -96 - 13 * math.sin(i * 1.9) - 10, 13, by('#000', 1, shader=rg(x - 4, -108, 20, ['#FFF2B8', '#F0B63E', '#A86A14'])))
        for i in range(7):
            a = t * 1.6 + i * 1.7
            c.drawCircle(-70 + i * 24, -118 - 34 * abs(math.sin(a)) - 10, 3 + 2 * math.sin(a * 3), by('#FFF6CF', .8 * acik * abs(math.sin(a * 1.3))))
    c.drawRoundRect(skia.Rect(-112, -92, 112, 0), 8, 8, by('#000', 1, shader=dg(0, -92, 0, 0, ['#8A5328', '#4E2A13'])))
    for x in (-84, 0, 84):
        c.drawRect(skia.Rect(x - 10, -92, x + 10, 0), by('#C8963F'))
    if acik < .98:
        with kon(c, 0, -90 - 40 * acik, 1 - .15 * acik, 0):
            with katman(c, 1 - acik):
                c.drawPath(yl('M -114 0 C -114 -74 114 -74 114 0 Z'), by('#000', 1, shader=dg(0, -60, 0, 0, ['#A5672F', '#5E3417'])))
                for x in (-84, 0, 84):
                    c.drawLine(x * 1.0, 0, x * .92, -46 if x else -55, cz('#C8963F', 19))
    c.drawRoundRect(skia.Rect(-19, -100, 19, -60), 6, 6, by('#E3B34C'))
    c.drawCircle(0, -82, 6, by('#3A2012'))


def kitap(c, t=0.0, isikl=1.0):
    """açık, eski bir kitap (yazı taklidi çizgilerle); merkez (0,0), ~760 px"""
    isik(c, 0, -60, 760, '#FFD88A', .38 * isikl)
    c.drawPath(yl('M -400 40 C -260 -10 -110 0 0 46 C 110 0 260 -10 400 40 L 400 74 C 260 28 110 34 0 84 C -110 34 -260 28 -400 74 Z'), by('#4A2A18'))
    for s in (-1, 1):
        with kon(c, 0, 0, 1, 0, s):
            g = yl('M 0 40 C 100 -14 250 -26 384 24 L 352 -170 C 240 -212 100 -206 0 -152 Z')
            c.drawPath(g, by('#000', 1, shader=dg(0, 0, 384, 0, ['#B99A66', '#F3E3BE', '#FBF1D6', '#E2CB9A'], [0, .16, .6, 1])))
            for j in range(8):
                p = j / 8
                y0, y1 = lp(-128, 14, p), lp(-160, 6, p)
                q = skia.Path()
                q.moveTo(34 + 4 * p, y0)
                q.quadTo(170, y0 - 44, 332 + 26 * p, y1 + 6)
                c.drawPath(q, cz('#6B5130', 5, .34))
    c.drawLine(0, -152, 0, 42, cz('#7A5C34', 5, .6))


def yildiz8(c, r, renk='#E3B34C', a=1.0, kal=3, dolu=False):
    """sekiz köşeli Selçuklu yıldızı"""
    for q in (0, 45):
        with kon(c, 0, 0, 1, q):
            rr = skia.Rect(-r * .707, -r * .707, r * .707, r * .707)
            c.drawRect(rr, by(renk, a) if dolu else cz(renk, kal, a, uc=False))


def harf_isik(c, metin, x, y, ad, boy, renk, a, p=1.0, aralik=0, hiza='orta'):
    """hafifçe yükselerek beliren yazı"""
    if a * p > .003:
        yaz(c, metin, x, y + 26 * (1 - cik(p)), ad, boy, renk, a * cl(p), golge=1, aralik=aralik, hiza=hiza)


def filiz(c, p, t=0.0, renk='#5FA45F'):
    """topraktan çıkan filiz → fidan; p 0..1"""
    b = 30 + 190 * p
    c.drawPath(egri([(0, 0), (4, -b * .5), (0, -b)]), cz('#4C7D3F', 5 + 6 * p))
    n = 2 + int(7 * p)
    for i in range(n):
        u = (i + 1) / n
        s = (-1) ** i
        with kon(c, 0, -b * u, .35 + .75 * p, s * (52 - 20 * u) + 4 * math.sin(t * 1.3 + i), None):
            c.scale(s, 1)
            c.drawPath(yl('M 0 0 C 16 -34 62 -44 92 -22 C 66 8 24 14 0 0 Z'), by(kar_renk(renk, '#B7DC8A', .3 * u)))


def ulke_yollari():
    import json
    import os
    from .cizim import KOK
    k = ('ulke',)
    if k not in _ONB:
        d = json.load(open(os.path.join(KOK, 'veri', 'turkiye.json'), encoding='utf-8'))

        def yol(h):
            p = skia.Path()
            q = np.array(h, float).reshape(-1, 2)
            p.addPoly([skia.Point(float(a), float(b)) for a, b in q], True)
            return p
        _ONB[k] = ([(kk, [yol(h) for h in v['p']]) for kk, v in d['il'].items()], [yol(h) for h in d['komsu']], [yol(h) for h in d['gol']])
    return _ONB[k]


def izdus(enlem, boylam):
    kx = math.cos(math.radians(39.0)) * 111.32
    return (boylam - 35.0) * kx * 10, -(enlem - 39.0) * 110.57 * 10


def harita(c, cx, cy, s, vurgu='31', renk='#E3B34C', guc=1.0):
    """Türkiye haritası; (cx, cy) harita birimi ekran ortasına, s ölçek"""
    il, komsu, gol = ulke_yollari()
    c.drawRect(skia.Rect(0, 0, W, H), by('#000', 1, shader=dg(0, 0, 0, H, ['#12304A', '#0A1C30'])))
    c.save()
    c.translate(W / 2, H / 2)
    c.scale(s, s)
    c.translate(-cx, -cy)
    for p in komsu:
        c.drawPath(p, by('#1B2836'))
    for k, yy in il:
        for p in yy:
            c.drawPath(p, by(kar_renk('#33465C', renk, guc) if k == vurgu else '#33465C'))
            c.drawPath(p, cz('#6B83A0', 1.4 / s, .8))
    for p in gol:
        c.drawPath(p, by('#12304A'))
    c.restore()
