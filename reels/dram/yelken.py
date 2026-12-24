"""Sözün Özü, 1: Üç Denizci. “Karamsar rüzgârdan şikâyet eder, iyimser değişmesini bekler, gerçekçi ise yelkeni ona göre ayarlar.”
Fırtınalı deniz, üç tekne ve üç denizci, deniz feneri, gün doğumu. Hepsi kodla çizilir."""
import functools
import math

import numpy as np
import skia

from .cizim import W, H, by, cz, dg, rg, yl, kon, kar_renk, lp, cl, katman, isik, yaz, ar, yum, gen, cik, vinyet, rk
from .kisiler import yuz, TEN_G, TEN_Y
from .ortak import buyuk, etiket, kirpma

# ------------------------------------------------------------------ renkler: 0 fırtına, 1 şafak, 2 gün doğumu
PAL = [
    dict(gok=['#04071A', '#0B1233', '#18224A', '#2A3766'], deniz=['#27365F', '#141E42', '#080E25'], kopuk='#A9BBE4', bulut='#080C22', bulut_a='#3A4878',
         ufuk_i='#4A5A8C'),
    dict(gok=['#1C2860', '#4A4C8C', '#B27A9C', '#F6AA8E'], deniz=['#B78698', '#4B4F88', '#1E2656'], kopuk='#FBDCD2', bulut='#3A3A70', bulut_a='#F0A8A4',
         ufuk_i='#FFC8A2'),
    dict(gok=['#2C4890', '#8A86BA', '#F7B08A', '#FFE3AE'], deniz=['#FFCF98', '#C48892', '#3A4886'], kopuk='#FFF3E0', bulut='#C99AB2', bulut_a='#FFE2C2',
         ufuk_i='#FFF2CC'),
]


@functools.lru_cache(512)
def _pal(p):
    i = min(1, int(p))
    q = p - i
    a, b = PAL[i], PAL[i + 1]
    return {k: ([kar_renk(x, y, q) for x, y in zip(a[k], b[k])] if isinstance(a[k], list) else kar_renk(a[k], b[k], q)) for k in a}


def pal(p):
    return _pal(round(cl(p, 0, 2), 3))


# ------------------------------------------------------------------ zaman yardımcıları
def simsek_g(t, t0):
    """şimşek parlaklığı: iki çakış"""
    u = t - t0
    if u < 0:
        return 0.0
    g = math.exp(-u * 8) if u < .07 else .5 * math.exp(-(u - .07) * 9)
    if u >= .15:
        g = max(g, .85 * math.exp(-(u - .15) * 7))
    return g if g > .01 else 0.0


def yol_al(u, t0, t1, v):
    """t0'da duran, t1'e kadar hızlanıp v ile süren cismin aldığı yol"""
    if u <= t0:
        return 0.0
    if u <= t1:
        return v * (u - t0) ** 2 / (2 * (t1 - t0))
    return v * (t1 - t0) / 2 + v * (u - t1)


class zum:
    def __init__(self, c, z, x=W / 2, y=H / 2):
        self.c, self.m = c, (z, x, y)

    def __enter__(self):
        z, x, y = self.m
        self.c.save()
        self.c.translate(x, y)
        self.c.scale(z, z)
        self.c.translate(-x, -y)

    def __exit__(self, *_):
        self.c.restore()


# ------------------------------------------------------------------ gökyüzü
@functools.lru_cache(6)
def _bulutlar(i, tohum=5):
    P = PAL[i]
    w, h = 2200, 1000
    s = skia.Surface(w, h)
    c = s.getCanvas()
    c.clear(skia.Color(0, 0, 0, 0))
    r = np.random.default_rng(tohum)
    for _ in range(36):
        x, y = r.random() * w, r.random() ** 1.15 * (h - 160) + 40
        bw = 200 + 430 * r.random()
        bh = bw * (.18 + .14 * r.random())
        renk = kar_renk(P['bulut'], P['bulut_a'], .08 + .62 * y / h)
        a = (.55 + .4 * r.random()) * (1 if i == 0 else .75)
        for dx in (-w, 0, w):
            if -bw < x + dx < w + bw:
                c.drawOval(skia.Rect(x + dx - bw, y - bh, x + dx + bw, y + bh), by(renk, a, bulan=30))
                c.drawOval(skia.Rect(x + dx - bw * .7, y - bh * .2, x + dx + bw * .7, y + bh * .9), by(kar_renk(renk, P['bulut_a'], .35), a * .35, bulan=24))
    return s.makeImageSnapshot()


def gok(c, p, t, ufuk=900, bulut=1.0, simsek=0.0, kay=0.0, hiz=1.0, gunes_x=540):
    P = pal(p)
    c.drawRect(skia.Rect(0, -10, W, ufuk + 6), by('#000', 1, shader=dg(0, 0, 0, ufuk, P['gok'], [0, .38, .76, 1])))
    if p > .55:
        q = cl((p - .55) / 1.0)
        gy = ufuk - 30 - 250 * cl(p - 1, 0, 1)
        isik(c, gunes_x, gy, 1000, '#FFD6A0', .55 * q)
        isik(c, gunes_x, gy, 260, '#FFF0D0', .55 * q)
        c.drawCircle(gunes_x, gy, 74, by('#FFF4DA', .96 * q))
    if bulut > 0:
        i = min(1, int(cl(p, 0, 2)))
        q = cl(p, 0, 2) - i
        sy = ufuk / 930
        off = -((kay + t * 22 * hiz) % 2200)
        for j, a in ((i, 1 - q), (i + 1, q)):
            if a * bulut < .01:
                continue
            im = _bulutlar(j)
            pb = skia.Paint(AntiAlias=True)
            pb.setAlphaf(cl(a * bulut))
            c.save()
            c.scale(1, sy)
            for dx in (0, 2200):
                c.drawImage(im, off + dx - 300, -40, skia.SamplingOptions(skia.FilterMode.kLinear), pb)
            c.restore()
    if simsek > 0:
        c.drawRect(skia.Rect(0, 0, W, ufuk), by('#000', .55 * simsek, mod=skia.BlendMode.kScreen,
                                                  shader=dg(0, 0, 0, ufuk, [('#5A6AB0', .9), ('#A8B8F0', .6), ('#5A6AB0', .2)])))
    c.drawRect(skia.Rect(0, ufuk - 260, W, ufuk + 6), by('#000', 1, shader=dg(0, ufuk - 260, 0, ufuk, [(P['ufuk_i'], 0), (P['ufuk_i'], .6)])))


def simsek_ciz(c, g, tohum=1, x0=700, ufuk=900, y0=150):
    if g <= .02:
        return
    r = np.random.default_rng(tohum)
    pts, x, y = [(x0, y0)], x0, y0
    while y < ufuk - 30:
        y += 34 + 46 * r.random()
        x += (r.random() - .5) * 100
        pts.append((x, y))
    ana = skia.Path()
    ana.moveTo(*pts[0])
    for q in pts[1:]:
        ana.lineTo(*q)
    dallar = []
    for j in (len(pts) // 3, len(pts) // 2 + 1):
        d = skia.Path()
        xx, yy = pts[j]
        d.moveTo(xx, yy)
        yon = 1 if r.random() > .5 else -1
        for _ in range(4):
            yy += 30 + 28 * r.random()
            xx += yon * (30 + 40 * r.random())
            d.lineTo(xx, yy)
        dallar.append(d)
    for yol, k in [(ana, 1.0)] + [(d, .55) for d in dallar]:
        c.drawPath(yol, cz('#8FA6FF', 30 * k, .30 * g, bulan=20))
        c.drawPath(yol, cz('#E6ECFF', 8 * k, .85 * g, bulan=2))
        c.drawPath(yol, cz('#FFFFFF', 3 * k, g))


def parla(c, g):
    if g > .01:
        c.drawRect(skia.Rect(0, 0, W, H), by('#C3CEFF', .20 * g, mod=skia.BlendMode.kScreen))


# ------------------------------------------------------------------ deniz
def _dalga(x, t, q, f, kx=0.0, olc=1.0):
    """q (0 ufuk → 1 ön) derinliğindeki dalga yüzeyinin yüksekliği (yukarı +)"""
    A = (5 + 112 * q ** 1.6) * (.16 + .84 * f) * olc
    L = (170 + 860 * q) * olc
    k = 6.2832 / L
    v = (1.05 + .85 * q) * (.55 + .45 * f)
    ph = q * 9.1
    X = x + kx * (.10 + .90 * q)
    s1 = np.sin(k * X - v * t + ph)
    s1 = s1 + ((((s1 + 1) / 2) ** 1.8 * 2 - 1) - s1) * f  # fırtınada sivri tepe, geniş çukur
    return A * (s1 + .34 * np.sin(2.13 * k * X + 1.45 * v * t + ph * 1.3) + .2 * np.sin(.47 * k * X - .55 * v * t + 2 * ph)) / 1.5


def taban(ufuk, q):
    return ufuk + (H + 180 - ufuk) * q ** 1.45


def derinlik(ufuk, y0):
    return cl((y0 - ufuk) / (H + 180 - ufuk), .02, 1) ** (1 / 1.45)


def _cizgi(xs, ys):
    p = skia.Path()
    p.moveTo(float(xs[0]), float(ys[0]))
    for x, y in zip(xs[1:], ys[1:]):
        p.lineTo(float(x), float(y))
    return p


def deniz(c, p, t, ufuk=900, f=1.0, n=9, kx=0.0, olc=1.0, nesne=(), yansima=0.0, gunes_x=540):
    """katmanlı dalgalar; nesne: [(taban_y, ciz(c))] — doğru katmanların arasına çizilir"""
    P = pal(p)
    c.drawRect(skia.Rect(0, ufuk - 1, W, H + 10), by('#000', 1, shader=dg(0, ufuk, 0, H, P['deniz'], [0, .42, 1])))
    if yansima > 0:
        r = np.random.default_rng(9)
        for i in range(70):
            dd = r.random() ** 1.7
            yy = ufuk + 4 + dd * (H - ufuk) * .85
            w = (24 + 300 * dd) * (.35 + r.random())
            xx = gunes_x + (r.random() - .5) * (50 + 520 * dd) + 16 * math.sin(t * 1.4 + i)
            c.drawRoundRect(skia.Rect(xx - w / 2, yy - 2 - 5 * dd, xx + w / 2, yy + 2 + 5 * dd), 6, 6,
                            by('#FFE6B8', yansima * (.8 - .55 * dd) * (.45 + .55 * r.random()), mod=skia.BlendMode.kScreen))
    xs = np.linspace(-80, W + 80, 88)
    nes = sorted(nesne, key=lambda q: q[0])
    k = 0
    for j in range(n):
        q = (j + 1) / n
        y0 = taban(ufuk, q)
        while k < len(nes) and nes[k][0] < y0:
            nes[k][1](c)
            k += 1
        ys = y0 - _dalga(xs, t, q, f, kx, olc)
        yol = _cizgi(xs, ys)
        yol.lineTo(float(xs[-1]), H + 400)
        yol.lineTo(float(xs[0]), H + 400)
        yol.close()
        ust = kar_renk(P['deniz'][0], P['deniz'][1], q ** .8)
        alt = kar_renk(P['deniz'][1], P['deniz'][2], q)
        A = (5 + 112 * q ** 1.6) * olc
        c.drawPath(yol, by('#000', 1, shader=dg(0, y0 - A, 0, y0 + 140 + 320 * q,
                                                 [kar_renk(ust, P['kopuk'], (.10 + .22 * f) * q), ust, alt], [0, .3, 1])))
        tepe = _cizgi(xs, ys)
        c.drawPath(tepe, cz(P['kopuk'], 1.5 + 5 * q * olc, (.16 + .45 * f) * (.35 + .65 * q)))
        c.drawPath(_cizgi(xs, ys + (10 + 26 * q) * olc), cz(P['kopuk'], 1 + 2 * q, (.06 + .14 * f) * q))
        if f > .35:
            g = (f - .35) / .65 * q
            for i in range(1, len(xs) - 1):
                if ys[i] < ys[i - 1] and ys[i] <= ys[i + 1]:
                    rx, ry = 46 * q * olc, 11 * q * olc
                    c.drawOval(skia.Rect(xs[i] - rx * 1.2, ys[i] - ry, xs[i] + rx, ys[i] + ry * 1.3), by(P['kopuk'], .55 * g, bulan=5 + 6 * q))
    while k < len(nes):
        nes[k][1](c)
        k += 1


def yagmur(c, t, n=160, a=.5, egim=.30, buyuk=1.0, tohum=3, hiz=1.0):
    if n <= 0 or a <= .01:
        return
    r = np.random.default_rng(tohum)
    X, Y, D = r.random(n), r.random(n), r.random(n)
    yollar = [skia.Path(), skia.Path(), skia.Path()]
    for i in range(n):
        d = D[i]
        v = (1700 + 1500 * d) * hiz
        L = (36 + 90 * d) * buyuk
        s = (Y[i] * 2300 + t * v) % 2300
        y = s - 160
        x = (X[i] * 1500 - s * egim) % 1500 - 210
        b = 0 if d < .5 else 1 if d < .85 else 2
        yollar[b].moveTo(x, y)
        yollar[b].lineTo(x + L * egim, y - L)
    for b, yol in enumerate(yollar):
        c.drawPath(yol, cz('#CFDAFF', (1.2, 2.2, 3.6)[b] * buyuk, a * (.35, .55, .45)[b], bulan=(0, .6, 2.5)[b]))


# ------------------------------------------------------------------ tekne
TK = dict(
    karamsar=dict(govde='#3A4361', serit='#8F96AC', yelken='#B9BCC8', yelken_k='#7C8197', mont='#6F7C96', sapka='#4C5675'),
    iyimser=dict(govde='#2C7C84', serit='#F4E3BA', yelken='#F3E7C9', yelken_k='#BCAA88', mont='#F2C14E', sapka='#F2C14E'),
    gercekci=dict(govde='#233466', serit='#F3EEE4', yelken='#F8F1E2', yelken_k='#C4B49C', mont='#E4572E', sapka='#24365F'),
)
MX, UST, BOM = 40, -930, -390   # direk x, yelken tepesi, bumba yüksekliği (tekne yereli: su çizgisi y=0, pruva sağda)
GOVDE = 'M -304 -80 L 288 -98 C 304 -98 312 -92 304 -80 C 286 -30 252 6 204 20 C 90 42 -160 42 -264 24 C -290 18 -300 -8 -304 -80 Z'


def bumba_x(t, dol, ruz=1.0, faz=0.0):
    return lp(-210, -300, dol) + (1 - dol) * ruz * 36 * math.sin(t * 4.7 + faz)


def _yelken_kenar(bas, kose, dol, flap, t, faz, n=18, sark=1.0, bomb=62):
    (x0, y0), (x1, y1) = bas, kose
    dx, dy = x1 - x0, y1 - y0
    L = math.hypot(dx, dy)
    nx, ny = -dy / L, dx / L
    pts = []
    for i in range(n + 1):
        u = i / n
        b = math.sin(math.pi * u)
        off = dol * bomb * b - (1 - dol) * 24 * b * sark + flap * 22 * b * math.sin(u * 17 - t * 21 + faz)
        pts.append((x0 + dx * u + nx * off, y0 + dy * u + ny * off))
    return pts


def _yelken(c, t, k, bas, ayak, kose, dol, ruz, faz, serit=None):
    """üçgen yelken: bas (tepe), ayak (direk dibi / pruva), kose (arka köşe)"""
    flap = (1 - dol) * ruz
    kenar = _yelken_kenar(bas, kose, dol, flap, t, faz)
    yol = skia.Path()
    yol.moveTo(*bas)
    for q in kenar[1:]:
        yol.lineTo(*q)
    mx_, my_ = (kose[0] + ayak[0]) / 2, (kose[1] + ayak[1]) / 2 + 10 * dol + flap * 9 * math.sin(t * 13 + faz)
    yol.quadTo(mx_, my_, *ayak)
    yol.close()
    c.drawPath(yol, by(k['yelken']))
    c.save()
    c.clipPath(yol, True)
    x0, x1 = min(bas[0], kose[0], ayak[0]), max(bas[0], kose[0], ayak[0])
    sol_lit = kose[0] < ayak[0]
    renkler = [('#FFFFFF', .30 * dol + .05), (k['yelken'], 0), (k['yelken_k'], .55 + .25 * (1 - dol))]
    if not sol_lit:
        renkler = renkler[::-1]
    c.drawRect(skia.Rect(x0 - 20, bas[1] - 20, x1 + 20, max(ayak[1], kose[1]) + 30), by('#000', 1, shader=dg(x0, 0, x1, 0, renkler, [0, .45, 1])))
    if serit:
        c.drawPath(yl(f'M {ayak[0]-400} {ayak[1]-44} L {ayak[0]+400} {ayak[1]-44} L {ayak[0]+400} {ayak[1]-24} L {ayak[0]-400} {ayak[1]-24} Z'), by(serit, .9))
    # dikiş çizgileri ya da kırışıklar
    for j in range(1, 6):
        u = j / 6
        a = (lp(bas[0], ayak[0], u), lp(bas[1], ayak[1], u))
        bb = kenar[int(round(u * (len(kenar) - 1)))]
        m = ((a[0] + bb[0]) / 2, (a[1] + bb[1]) / 2)
        if dol > .05:
            sk = skia.Path()
            sk.moveTo(*a)
            sk.quadTo(m[0] - 24 * dol, m[1] + 10 * dol, *bb)
            c.drawPath(sk, cz(k['yelken_k'], 2.2, .45 * dol))
        if flap > .05:
            kr = skia.Path()
            kr.moveTo(*a)
            w = 26 * math.sin(t * 19 + j * 1.7 + faz)
            kr.quadTo(m[0] + w, m[1] - w * .6, *bb)
            c.drawPath(kr, cz(k['yelken_k'], 7, .30 * flap, bulan=4))
            c.drawPath(kr, cz('#FFFFFF', 3, .18 * flap, bulan=2))
    c.restore()
    c.drawPath(yol, cz(kar_renk(k['yelken_k'], '#000000', .25), 2.5, .6))


def _sarili(c, k, bx):
    """indirilmiş, bumbaya sarılmış yelken"""
    yol = yl(f'M {MX-8} {BOM-62} C {MX-60} {BOM-80} {bx+40} {BOM-56} {bx+6} {BOM-18} C {bx+30} {BOM+8} {MX-40} {BOM+12} {MX-8} {BOM-4} Z')
    c.drawPath(yol, by(k['yelken']))
    c.save()
    c.clipPath(yol, True)
    c.drawRect(skia.Rect(bx - 20, BOM - 90, MX + 20, BOM + 20), by('#000', 1, shader=dg(0, BOM - 80, 0, BOM + 10, [('#FFFFFF', .25), (k['yelken'], 0), (k['yelken_k'], .7)])))
    for i in range(1, 5):
        x = lp(MX - 20, bx + 30, i / 5)
        c.drawLine(x, BOM - 74, x + 6, BOM + 10, cz('#7A5236', 6, .9))
    c.restore()
    c.drawLine(MX, UST - 20, MX - 2, BOM - 60, cz('#2A2E40', 2.5, .7))   # mandar


def tekne(c, t, kim, dol=0.0, sarili=False, ic=None, ruz=1.0, faz=0.0, serp=0.0):
    k = TK[kim]
    bx = bumba_x(t, dol, ruz, faz)
    ip = cz('#20253A', 3, .85)
    c.drawLine(MX, UST - 18, -296, -86, ip)                     # kıç istralyası
    if sarili:
        _yelken(c, t, k, (MX + 8, UST + 40), (296, -102), (lp(170, 120, 0), -230), 0, ruz * .9, faz + 1)   # flok çırpınıyor
        _sarili(c, k, bx)
    else:
        _yelken(c, t, k, (MX - 8, UST), (MX - 8, BOM - 6), (bx, BOM + 4), dol, ruz, faz, serit=k['mont'] if kim == 'gercekci' else None)
        _yelken(c, t, k, (MX + 8, UST + 40), (296, -102), (lp(178, 128, dol), lp(-250, -214, dol)), dol, ruz, faz + 2.1)
    c.drawLine(MX, UST - 18, 300, -100, ip)                     # baş istralyası
    # direk
    c.drawRoundRect(skia.Rect(MX - 11, UST - 34, MX + 11, -74), 6, 6, by('#9AA1B4'))
    c.drawRect(skia.Rect(MX - 11, UST - 34, MX - 4, -74), by('#EEF1F8', .55))
    c.drawRect(skia.Rect(MX + 4, UST - 34, MX + 11, -74), by('#1A1E30', .35))
    c.drawCircle(MX, UST - 40, 9, by('#D7DCE8'))
    # bumba
    c.drawLine(MX, BOM, bx, BOM + 4, cz('#7A5236', 17))
    c.drawLine(MX, BOM - 5, bx, BOM - 1, cz('#C9965E', 4, .6))
    if ic:
        ic(c, bx)
    # gövde
    g = yl(GOVDE)
    c.drawPath(g, by(k['govde']))
    c.save()
    c.clipPath(g, True)
    c.drawRect(skia.Rect(-320, -110, 320, 60), by('#000', 1, shader=dg(0, -100, 0, 40, [('#FFFFFF', .20), ('#000000', 0), ('#03061A', .5)], [0, .4, 1])))
    c.drawPath(yl('M -320 -62 L 320 -80 L 320 -62 L -320 -44 Z'), by(k['serit']))
    c.drawRect(skia.Rect(-320, -110, 320, 60), by('#000', 1, shader=dg(-310, 0, 310, 0, [('#03061A', .35), ('#000000', 0), ('#FFFFFF', .10)])))
    c.restore()
    c.drawPath(yl('M -304 -80 L 288 -98 C 300 -98 308 -94 304 -84'), cz(kar_renk(k['govde'], '#FFFFFF', .40), 7))
    if serp > .02:
        r = np.random.default_rng(int(t * 12))
        for _ in range(26):
            a = r.random()
            x = 250 + 90 * a + 40 * r.random()
            y = -20 - 160 * a * r.random() - 30 * r.random()
            c.drawCircle(x, y, 3 + 8 * r.random(), by('#EAF1FF', serp * (.35 + .5 * r.random()), bulan=1.5))


# ------------------------------------------------------------------ denizciler
KIM = dict(
    karamsar=dict(mont='#6F7C96', sapka='#4C5675', ten=TEN_Y, biyik='#A9AEBD', yasli=.6, sakal='#A9AEBD', sakal_a=.95, kas='#8E919E', tur='lodos'),
    iyimser=dict(mont='#F2C14E', sapka='#EDB63A', ten=TEN_G, biyik=None, yasli=0, sakal=None, kas='#5A3A26', tur='lodos'),
    gercekci=dict(mont='#E4572E', sapka='#24365F', ten=kar_renk(TEN_G, TEN_Y, .5), biyik=None, yasli=.15, sakal='#3B2219', sakal_a=.45, kas='#2E1C17', tur='bere'),
)


def _lodos(c, renk):
    """denizci yağmur şapkası (önden). (0,0) yüz merkezi"""
    koyu = kar_renk(renk, '#000000', .30)
    with kon(c, 0, -6):
        tepe = yl('M -60 -50 C -66 -108 -30 -128 0 -128 C 30 -128 66 -108 60 -50 Z')
        c.drawPath(tepe, by(renk))
        c.drawPath(tepe, by('#000', 1, shader=dg(-60, 0, 60, 0, [('#000000', .30), ('#000000', 0), ('#FFFFFF', .28)], [0, .55, 1])))
        for x in (-30, 0, 30):
            c.drawPath(yl(f'M {x * .25:.1f} -126 C {x * .8:.1f} -114 {x:.1f} -86 {x:.1f} -54'), cz(koyu, 2.2, .45))
        siper = yl('M -114 -54 C -106 -84 106 -84 114 -54 C 102 -34 -102 -34 -114 -54 Z')
        c.drawPath(siper, by(renk))
        c.drawPath(siper, by('#000', 1, shader=dg(0, -84, 0, -36, [('#FFFFFF', .25), ('#000000', 0), ('#000000', .35)])))
        c.drawPath(siper, cz(koyu, 3, .6))


def _bere(c, renk):
    koyu = kar_renk(renk, '#000000', .32)
    tepe = yl('M -61 -44 C -66 -118 66 -118 61 -44 Z')
    c.drawPath(tepe, by(renk))
    c.save()
    c.clipPath(tepe, True)
    for x in range(-60, 61, 13):
        c.drawLine(x, -40, x * .7, -118, cz(koyu, 3, .35))
    c.drawRect(skia.Rect(-70, -120, 70, -40), by('#000', 1, shader=dg(-60, 0, 60, 0, [('#000000', .3), ('#000000', 0), ('#FFFFFF', .22)], [0, .55, 1])))
    c.restore()
    bant = yl('M -65 -60 C -30 -74 30 -74 65 -60 L 63 -36 C 30 -50 -30 -50 -63 -36 Z')
    c.drawPath(bant, by(kar_renk(renk, '#FFFFFF', .12)))
    c.save()
    c.clipPath(bant, True)
    for x in range(-64, 65, 10):
        c.drawLine(x, -76, x, -30, cz(koyu, 3, .4))
    c.restore()


def _bas(c, kim, **yk):
    K = KIM[kim]
    ten = K['ten']
    for x in (-56, 56):
        c.drawOval(skia.Rect(x - 9, -14, x + 9, 14), by(kar_renk(ten, '#A85B4C', .25)))
    if K['tur'] == 'bere':
        for m in (-1, 1):
            with kon(c, 0, 0, 1, sx=m):
                c.drawPath(yl('M 50 -44 C 60 -26 60 -6 56 6 L 50 4 C 50 -12 48 -28 42 -40 Z'), by('#2E1C17'))
    yk.setdefault('kas', K['kas'])
    yuz(c, 56, ten, yasli=K['yasli'], biyik=K['biyik'], **yk)
    if K['sakal']:
        c.drawPath(yl('M -54 4 C -52 40 -32 70 0 72 C 32 70 52 40 54 4 C 46 30 32 46 16 46 C 8 43 -8 43 -16 46 C -32 46 -46 30 -54 4 Z'),
                   by(K['sakal'], K['sakal_a']))
    if K['tur'] == 'lodos':
        _lodos(c, K['sapka'])
    else:
        _bere(c, K['sapka'])


def _kol(c, a, e, b, renk, ten, yumruk=False, dirsek=False):
    yol = skia.Path()
    yol.moveTo(*a)
    if dirsek:
        yol.lineTo(*e)
        yol.lineTo(*b)
    else:
        yol.quadTo(*e, *b)
    c.drawPath(yol, cz(kar_renk(renk, '#000000', .35), 58))
    c.drawPath(yol, cz(renk, 50))
    # manşet
    dx, dy = b[0] - e[0], b[1] - e[1]
    L = math.hypot(dx, dy) + 1e-6
    ux, uy = dx / L, dy / L
    m = (b[0] - ux * 16, b[1] - uy * 16)
    c.drawLine(m[0] - uy * 25, m[1] + ux * 25, m[0] + uy * 25, m[1] - ux * 25, cz(kar_renk(renk, '#000000', .25), 12))
    r = 24 if yumruk else 21
    c.drawCircle(b[0] + ux * 8, b[1] + uy * 8, r, by(ten))
    if yumruk:
        for j in range(3):
            c.drawLine(b[0] + ux * 8 - uy * (j - 1) * 11 + ux * 10, b[1] + uy * 8 + ux * (j - 1) * 11 + uy * 10,
                       b[0] + ux * 8 - uy * (j - 1) * 11 + ux * 20, b[1] + uy * 8 + ux * (j - 1) * 11 + uy * 20, cz('#A85B4C', 2.4, .6))


def denizci(c, t, kim, poz='dur', p=1.0, otur=0.0, bas_a=0.0, el=None, **yk):
    """yağmurluklu denizci (önden, beline kadar). (0,0) ayak hizası; kafa merkezi y≈-634.
    poz: dur / yumruk (p: kaldırma) / ense (eller başın arkasında) / cek (el: iki elin yerel konumu)"""
    K = KIM[kim]
    mont, ten = K['mont'], K['ten']
    nef = math.sin(t * 1.8 + len(kim)) * 2.5
    with kon(c, 0, otur * 230 + nef * .4):
        sol_a, sag_a = (-104, -482), (104, -482)
        kollar = []
        if poz == 'ense':
            kollar = [(sol_a, (-196, -668), (-40, -700), False), (sag_a, (196, -668), (40, -700), False)]
        elif poz == 'yumruk':
            s = math.sin(t * 15) * p
            b = (lp(146, 170 + 12 * s, p), lp(-236, -812 + 10 * math.cos(t * 15) * p, p))
            e = (lp(152, 214, p), lp(-372, -600, p))
            kollar = [(sol_a, (-150, -380), (-150, -246), False), (sag_a, e, b, p > .4)]
        elif poz == 'cek' and el:
            (x1, y1), (x2, y2) = el
            kollar = [(sol_a, ((sol_a[0] + x1) / 2 - 30, (sol_a[1] + y1) / 2 + 70), (x1, y1), True),
                      (sag_a, ((sag_a[0] + x2) / 2 + 30, (sag_a[1] + y2) / 2 + 70), (x2, y2), True)]
        else:
            kollar = [(sol_a, (-150, -380), (-146, -240), False), (sag_a, (150, -380), (146, -240), False)]
        if poz == 'ense':
            for a, e, b, y in kollar:
                _kol(c, a, e, b, mont, ten, y, dirsek=True)
        # kapüşon (ensede toplanmış)
        c.drawPath(yl('M -78 -556 C -70 -620 70 -620 78 -556 C 40 -536 -40 -536 -78 -556 Z'), by(kar_renk(mont, '#000000', .38)))
        g = yl('M -62 -560 C -112 -544 -132 -496 -130 -420 C -128 -340 -130 -250 -134 -120 C -60 -104 60 -104 134 -120 C 130 -250 128 -340 130 -420 '
               'C 132 -496 112 -544 62 -560 Z')
        c.drawPath(g, by(mont))
        c.save()
        c.clipPath(g, True)
        c.drawRect(skia.Rect(-150, -570, 150, -100), by('#000', 1, shader=dg(-130, 0, 130, 0, [('#14081E', .50), ('#14081E', 0), ('#FFF2D0', .35)], [0, .55, 1])))
        c.drawPath(yl('M 0 -552 L 0 -100'), cz(kar_renk(mont, '#000000', .45), 5, .8))
        for y in (-500, -430, -360, -290, -220):
            c.drawRoundRect(skia.Rect(-12, y - 6, 12, y + 6), 4, 4, by('#F3EEE4', .9))
        c.drawPath(yl('M -130 -300 C -60 -288 -20 -290 -6 -292 L -6 -262 C -30 -258 -80 -258 -130 -270 Z'), by('#DDE3EE', .28))
        c.drawPath(yl('M 130 -300 C 60 -288 20 -290 6 -292 L 6 -262 C 30 -258 80 -258 130 -270 Z'), by('#DDE3EE', .28))
        c.drawRect(skia.Rect(-150, -570, 150, -100), by('#000', 1, shader=dg(0, -570, 0, -100, [('#FFFFFF', .12), ('#000000', 0), ('#000000', .25)])))
        c.restore()
        # yüksek yaka
        c.drawPath(yl('M -60 -566 C -44 -604 44 -604 60 -566 L 50 -526 C 24 -540 -24 -540 -50 -526 Z'), by(kar_renk(mont, '#000000', .18)))
        c.drawPath(yl('M -60 -566 C -44 -604 44 -604 60 -566'), cz(kar_renk(mont, '#FFFFFF', .30), 3, .7))
        if poz != 'ense':
            for a, e, b, y in kollar:
                _kol(c, a, e, b, mont, ten, y)
        c.drawPath(yl('M -24 -606 L 24 -606 L 26 -572 C 10 -562 -10 -562 -26 -572 Z'), by(kar_renk(ten, '#7A3B46', .28)))
        with kon(c, 0, -634 + nef * .4, 1, bas_a):
            _bas(c, kim, **yk)


def _ic(t, kim, x=-150, **kw):
    """teknenin içindeki denizci (tekne yereline göre)"""
    def f(c, bx):
        with kon(c, x, -10, .52):
            denizci(c, t, kim, **kw)
    return f


def _ic_cek(t, kim, x=-150, hiz=1.0, cek=1.0, **kw):
    """ana yelken iskotasını (halatı) çeken denizci; halat bumba ucundan kıçtaki makaraya iner"""
    def f(c, bx):
        A, B = (bx + 10, BOM + 6), (-96, -96)
        c.drawLine(A[0], A[1], B[0], B[1], cz('#E2D3B0', 5))
        c.drawCircle(B[0], B[1], 9, by('#2A2E40'))
        ph = (t * hiz * 1.6) % 1 if cek > 0 else .3
        u1 = lp(.32, .58, ph) if ph < .6 else lp(.58, .32, (ph - .6) / .4)
        ph2 = (ph + .5) % 1
        u2 = lp(.32, .58, ph2) if ph2 < .6 else lp(.58, .32, (ph2 - .6) / .4)
        if cek <= 0:
            u1, u2 = .40, .52
        pts = []
        for u in (u1, u2):
            X, Y = lp(A[0], B[0], u), lp(A[1], B[1], u)
            pts.append(((X - x) / .52, (Y + 10) / .52))
        pts.sort()
        with kon(c, x, -10, .52):
            denizci(c, t, kim, poz='cek', el=pts, **kw)
    return f


def tekne_n(t, kim, x, y0, s, ufuk, f=1.0, p=0.0, kx=0.0, olc=1.0, egim=0.0, sal=1.0, sil=0.0, **kw):
    """denizdeki tekne: deniz(nesne=[…]) için (taban_y, ciz)"""
    q = derinlik(ufuk, y0)

    def ciz(c):
        xs = np.linspace(x - 820 * s, x + 820 * s, 70)
        ys = y0 - _dalga(xs, t, q, f, kx, olc)
        yb = y0 - float(_dalga(x, t, q, f, kx, olc))
        d = 180 * s
        a = math.degrees(math.atan2(float(_dalga(x - d, t, q, f, kx, olc) - _dalga(x + d, t, q, f, kx, olc)), 2 * d)) * sal + egim
        kl = skia.Path()
        kl.moveTo(float(xs[0]), -4000)
        for xx, yy in zip(xs, ys):
            kl.lineTo(float(xx), float(yy + 18 * s))
        kl.lineTo(float(xs[-1]), -4000)
        kl.close()
        c.save()
        c.clipPath(kl, True)
        with kon(c, x, yb + 8 * s, s, a):
            tekne(c, t, kim, **kw)
        if sil > 0:
            with katman(c, sil, filtre=skia.ColorFilters.Blend(rk('#2A1C36'), skia.BlendMode.kSrcIn)):
                with kon(c, x, yb + 8 * s, s, a):
                    tekne(c, t, kim, **kw)
        c.restore()
        P = pal(p)
        m = (xs > x - 340 * s) & (xs < x + 340 * s)
        if m.sum() > 2:
            c.drawPath(_cizgi(xs[m], ys[m] + 6 * s), cz(P['kopuk'], 7 * s, .55, bulan=2))
    return (y0, ciz)


# ------------------------------------------------------------------ fener ve martı
def fener(c, t, g=1.0, isin=1.0):
    """deniz feneri: (0,0) kayanın su hizası ortası"""
    Ly = -468
    if isin > 0:
        a = t * 1.5
        for m in (0, math.pi):
            sx, sz = math.sin(a + m), math.cos(a + m)
            uz = 1700 * (.25 + .75 * abs(sx))
            gn = 60 + 220 * (1 - abs(sx))
            yol = skia.Path()
            yol.moveTo(0, Ly - 12)
            yol.lineTo(sx * uz, Ly - gn)
            yol.lineTo(sx * uz, Ly + gn * .7)
            yol.lineTo(0, Ly + 12)
            yol.close()
            c.drawPath(yol, by('#000', isin * (.30 + .25 * max(0, sz)), mod=skia.BlendMode.kScreen,
                               shader=dg(0, Ly, sx * uz, Ly, [('#FFE6A8', .9), ('#FFE6A8', .25), ('#FFE6A8', 0)], [0, .4, 1])))
            if sz > .8:
                isik(c, 0, Ly, 420, '#FFF2C8', isin * (sz - .8) * 3)
    c.drawPath(yl('M -190 30 C -170 -20 -120 -50 -60 -54 C 0 -64 60 -58 110 -40 C 160 -24 190 0 200 30 Z'), by('#141A30'))
    c.drawPath(yl('M -150 -10 C -110 -40 -60 -50 -10 -54 C 40 -56 80 -48 100 -40'), cz('#3A4268', 6, .5))
    kule = yl('M -70 -44 L -46 -420 L 46 -420 L 70 -44 Z')
    c.drawPath(kule, by('#ECE7DE'))
    c.save()
    c.clipPath(kule, True)
    for y0, y1 in ((-150, -210), (-290, -350)):
        c.drawRect(skia.Rect(-80, y1, 80, y0), by('#C8403A'))
    c.drawRect(skia.Rect(-80, -430, 80, -40), by('#000', 1, shader=dg(-70, 0, 70, 0, [('#1A1430', .55), ('#000000', 0), ('#FFFFFF', .20)], [0, .5, 1])))
    for y in (-120, -250, -380):
        c.drawRoundRect(skia.Rect(-9, y - 18, 9, y + 10), 6, 6, by('#2A2F45'))
    c.restore()
    c.drawRect(skia.Rect(-68, -436, 68, -420), by('#2A2F45'))
    for x in range(-60, 61, 15):
        c.drawLine(x, -436, x, -456, cz('#2A2F45', 3))
    c.drawLine(-66, -456, 66, -456, cz('#2A2F45', 3))
    c.drawRect(skia.Rect(-36, -502, 36, -436), by(kar_renk('#3A3A50', '#FFE9A8', g)))
    for x in (-36, -12, 12, 36):
        c.drawLine(x, -502, x, -436, cz('#2A2F45', 4))
    c.drawPath(yl('M -50 -500 L 0 -552 L 50 -500 Z'), by('#2A2F45'))
    c.drawCircle(0, -558, 9, by('#2A2F45'))
    if g > 0:
        isik(c, 0, Ly, 300, '#FFD98A', .65 * g)
        isik(c, 0, Ly, 90, '#FFF6DA', .9 * g)


def fener_n(t, x, y0, s, g=1.0, isin=1.0, a=1.0):
    def ciz(c):
        if a <= .01:
            return
        with katman(c, a):
            with kon(c, x, y0 + 4, s):
                fener(c, t, g, isin)
    return (y0, ciz)


def marti(c, x, y, s, t, faz=0.0, renk='#2E2440'):
    w = math.sin(t * 8.5 + faz)
    with kon(c, x, y, s):
        c.drawPath(yl(f'M -36 {-4 * w:.1f} Q -18 {-22 * w - 6:.1f} 0 0 Q 18 {-22 * w - 6:.1f} 36 {-4 * w:.1f}'), cz(renk, 5))


# ------------------------------------------------------------------ ortak çekimler
def firtina(c, t, ufuk, p=0.0, f=1.0, nesne=(), sg=0.0, simsekler=(), kx=0.0, olc=1.0, n=9, bulut=None, bulut_h=1.0, yansima=0.0, gunes_x=540):
    gok(c, p, t, ufuk, lp(1, .35, cl(p / 1.4)) if bulut is None else bulut, sg, kx * .06, bulut_h, gunes_x)
    for g, tohum, x0 in simsekler:
        simsek_ciz(c, g, tohum, x0, ufuk)
    deniz(c, p, t, ufuk, f, n, kx, olc, nesne, yansima, gunes_x)


def yakin(c, t, kim, z=2.1, y=820, x=W / 2, renk_p=0.0, sg=0.0, yag=1.0, f=1.0, kx=0.0, **kw):
    """yüz yakın planı: arkada bulanık fırtına, önde küpeşte"""
    with katman(c, 1, bulan=7):
        firtina(c, t, 1420, renk_p, f, sg=sg, kx=kx, olc=1.8, n=5)
    with kon(c, x, y + 634 * z, z):
        denizci(c, t, kim, **kw)
    k = TK[kim]
    c.drawPath(yl('M -40 1760 C 300 1730 780 1720 1120 1740 L 1120 1990 L -40 1990 Z'), by(k['govde']))
    c.drawPath(yl('M -40 1760 C 300 1730 780 1720 1120 1740'), cz(kar_renk(k['govde'], '#FFFFFF', .4), 14))
    c.drawRect(skia.Rect(-40, 1790, 1120, 1830), by(k['serit'], .9))
    yagmur(c, t, int(130 * yag), .55 * yag, buyuk=1.7, tohum=8)
    parla(c, sg)
    vinyet(c, .55)


def halat_yakin(c, t, u):
    """iskotayı el üstüne el çeken eller"""
    with katman(c, 1, bulan=10):
        firtina(c, t, 1150, 0, 1, olc=1.7, n=5)
    c.drawRect(skia.Rect(0, 0, W, H), by('#05081A', .30))
    A, B = np.array([1010.0, 140.0]), np.array([150.0, 1960.0])
    D = B - A
    L = float(np.hypot(*D))
    ux, uy = D / L
    nx, ny = -uy, ux
    per = .66
    ph = (u / per) % 1
    adim = .22 * L
    kay = math.floor(u / per) * adim + (adim * yum(ph / .62) if ph < .62 else adim)   # halat yalnızca tutarken kayar
    c.drawLine(*A, *B, cz('#05081A', 70, .45, bulan=14))
    c.drawLine(*A, *B, cz('#CDBB92', 52))
    c.drawLine(*(A + np.array([nx, ny]) * 12), *(B + np.array([nx, ny]) * 12), cz('#F2E6C8', 10, .55))
    bur = skia.Path()
    s = (kay % 34) - 34
    while s < L:
        P = A + D / L * s
        bur.moveTo(*(P + np.array([nx, ny]) * 24))
        bur.lineTo(*(P - np.array([nx, ny]) * 24 + D / L * 20))
        s += 34
    c.drawPath(bur, cz('#8E7A55', 5, .75))
    mont, ten = KIM['gercekci']['mont'], KIM['gercekci']['ten']
    if ph < .62:   # tut ve çek
        sv, off = lp(.22, .44, yum(ph / .62)), 0.0
    else:          # bırak, yukarı uzan
        sv, off = lp(.44, .22, yum((ph - .62) / .38)), 46 * math.sin(math.pi * (ph - .62) / .38)
    for sira, (ek, dip, bk) in enumerate(((0.0, np.array([930.0, 2080.0]), -70), (.24, np.array([170.0, 2080.0]), 90))):
        h = A + D * (sv + ek) + np.array([nx, ny]) * off
        e = (dip + h) / 2 + np.array([bk, 40])
        uu = np.linspace(0, 1, 24)[:, None]
        pts = (1 - uu) ** 2 * dip + 2 * (1 - uu) * uu * e + uu ** 2 * h
        tg = np.gradient(pts, axis=0)
        tg /= np.hypot(tg[:, 0], tg[:, 1])[:, None] + 1e-9
        nn = np.stack([-tg[:, 1], tg[:, 0]], 1)
        gg = (lp(118, 70, uu[:, 0] ** .8))[:, None]
        kol = skia.Path()
        kol.addPoly([skia.Point(*q) for q in np.concatenate([pts + nn * gg, (pts - nn * gg)[::-1]])], True)
        c.drawPath(kol, by(mont))
        c.drawPath(kol, cz(kar_renk(mont, '#000000', .35), 7))
        c.save()
        c.clipPath(kol, True)
        c.drawPath(_cizgi(*(pts - nn * gg * .55).T), cz('#FFF2D0', 22, .16, bulan=9))
        c.drawPath(_cizgi(*(pts + nn * gg * .75).T), cz('#3A0E10', 30, .25, bulan=12))
        for j in (8, 13):
            q0, q1 = pts[j] + nn[j] * gg[j] * .9, pts[j + 2] - nn[j + 2] * gg[j + 2] * .2
            c.drawLine(*q0, *q1, cz(kar_renk(mont, '#000000', .3), 5, .55))
        c.restore()
        with kon(c, float(h[0]), float(h[1]), 1, math.degrees(math.atan2(uy, ux)) - 90):
            c.drawRoundRect(skia.Rect(-60, -38, 60, 44), 32, 32, by(ten))
            c.drawRoundRect(skia.Rect(-60, -38, 60, 44), 32, 32, by('#000', 1, shader=dg(-60, 0, 60, 0, [('#7A3B46', .35), ('#000000', 0), ('#FFE2B8', .35)])))
            for j in range(4):
                xx = -42 + j * 28
                c.drawPath(yl(f'M {xx} -34 C {xx - 6} -10 {xx - 6} 14 {xx} 38'), cz('#A85B4C', 3, .6))
            c.drawPath(yl('M 52 -18 C 76 -6 72 22 50 28'), cz(ten, 24))
            c.drawRoundRect(skia.Rect(-66, 40, 66, 76), 14, 14, by(kar_renk(mont, '#000000', .25)))
    yagmur(c, t, 110, .5, buyuk=2.0, tohum=11)
    vinyet(c, .5)


def _mini(c, t, kim, x, y, s, dol=0.0, sarili=False, p=1.0):
    with kon(c, x, y, s, 2 * math.sin(t * 1.6 + len(kim))):
        tekne(c, t, kim, dol=dol, sarili=sarili, ruz=.8)
    c.drawPath(yl(f'M {x - 330 * s:.1f} {y + 8 * s:.1f} C {x - 120 * s:.1f} {y - 10 * s:.1f} {x + 120 * s:.1f} {y + 26 * s:.1f} {x + 330 * s:.1f} {y + 8 * s:.1f}'),
               cz('#FFE6D2', 7 * s / .2, .5))


# ------------------------------------------------------------------ sahneler (satır başına bir)
def s0(c, t, d, k):
    a = k('yalnızca') - .15
    g1, g2 = simsek_g(t, .10), simsek_g(t, k('fırtınaya') - .05)
    sg = max(g1, g2)
    U = 930
    q = yum(ar(t, a, a + .5))
    with zum(c, 1 + .07 * t / d, W / 2, H * .58):
        ns = [tekne_n(t, 'karamsar', 250, 1080, .30, U, dol=0, ic=_ic(t, 'karamsar', poz='yumruk', p=1)),
              tekne_n(t, 'iyimser', 850, 1170, .36, U, sarili=True, ic=_ic(t, 'iyimser', poz='ense', otur=1, agiz='gulumse')),
              tekne_n(t, 'gercekci', 560, 1330, .50, U, dol=0, ic=_ic(t, 'gercekci', otur=1, agiz='duz', bak=(.2, -1)))]
        firtina(c, t, U, nesne=ns, sg=sg, simsekler=[(g1, 2, 790), (g2, 5, 250)])
        yagmur(c, t, 170, .5)
    if q > 0:
        c.drawRect(skia.Rect(0, 0, W, H), by('#000', .62 * q, shader=rg(500, 1150, 640, [('#03050F', 0), ('#03050F', .25), ('#03050F', 1)], [0, .4, 1])))
        isik(c, 500, 1160, 420, '#FFC680', .22 * q)
    parla(c, sg)
    vinyet(c, .45)
    if t < a:
        buyuk(c, ['AYNI FIRTINA', 'ÜÇ DENİZCİ'], 470, t, -1, [96, 150], ['#FFFFFF', '#FFD08A'])
    else:
        buyuk(c, ['LİMANA DÖNEN', 'TEK KİŞİ'], 470, t, a, [96, 160], ['#FFFFFF', '#FF7F78'])


def s1(c, t, d, k):
    a, b = k('bağırdı') - .12, k('Neden') - .10
    g1, g2 = simsek_g(t, k('gökyüzüne') - .1), simsek_g(t, b + .08)
    if t < b:
        U = 760
        pr = yum(ar(t, a, a + .45))
        konus = t > a and math.sin(t * 15) > -.1
        ic = _ic(t, 'karamsar', x=-150, poz='yumruk', p=pr, bak=(.35, -.9), agiz='konus' if konus else 'uzgun', kas_h=.6, bas_a=-6 * pr, kirp=kirpma(t, 1.3))
        with zum(c, 1 + .05 * t, W / 2, H * .5):
            firtina(c, t, U, nesne=[tekne_n(t, 'karamsar', 700, 1360, 1.05, U, dol=0, ic=ic, olc=1.3)], sg=g1, simsekler=[(g1, 7, 300)], olc=1.3, n=8)
            yagmur(c, t, 190, .6)
        parla(c, g1)
        vinyet(c, .5)
    else:
        u = t - b
        konus = t < d - .5 and math.sin(u * 15) > -.15
        yakin(c, t, 'karamsar', z=2.05 + .06 * u, sg=g2, poz='yumruk', p=1, bak=(.3, -1), agiz='konus' if konus else 'uzgun', kas_h=.6, bas_a=-5,
              kirp=kirpma(u, 1.0))
        simsek_ciz(c, g2, 9, 860, 900, 360)


def s2(c, t, d, k):
    a, b, e = k('gülümsedi') - .12, k('Nasılsa') - .10, k('Ve') - .10
    if t < b:
        U = 760
        ic = _ic(t, 'iyimser', x=-130, poz='ense', otur=1, agiz='gulumse' if t > a else 'duz', goz='kapali' if t > a + .3 else 'acik', bak=(.3, -.7),
                 bas_a=lp(0, 5, yum(ar(t, a, a + .5))), allik=.9)
        with zum(c, 1 + .05 * t, W / 2, H * .5):
            firtina(c, t, U, f=.85, nesne=[tekne_n(t, 'iyimser', 680, 1360, 1.05, U, .85, sarili=True, ic=ic, olc=1.3)], olc=1.3, n=8)
            yagmur(c, t, 150, .5)
        vinyet(c, .5)
    elif t < e:
        u = t - b
        konus = t < e - .35 and math.sin(u * 15) > -.1
        yakin(c, t, 'iyimser', z=2.2 + .05 * u, poz='ense', goz='kapali', agiz='konus' if konus else 'gulumse', bas_a=5, allik=.9, f=.85)
    else:
        u = t - e
        U = 900
        ns = [tekne_n(t, 'iyimser', lp(640, 560, u / max(.1, d - e)), 1230, .40, U, sarili=True, ic=_ic(t, 'iyimser', poz='ense', otur=1, goz='kapali', agiz='gulumse'))]
        with zum(c, 1.08 - .06 * u / max(.1, d - e), W / 2, H * .55):
            firtina(c, t * 1.0, U, nesne=ns, bulut_h=14)
            yagmur(c, t, 160, .5)
        vinyet(c, .5)
        etiket(c, 'Saatlerce…', 560, cik(u / .4), 76, '#FFE2B0')


def s3(c, t, d, k):
    a, b, e = k('Kalktı') - .12, k('halatı') - .10, k('yelkeni') - .14
    U = 760
    if t < b:
        kalk = yum(ar(t, a, a + .45))
        bak = (.15, -1) if t < a else (lp(.15, .7, kalk), lp(-1, -.6, kalk))
        ic = _ic(t, 'gercekci', x=-150, poz='dur', otur=1 - kalk, bak=bak, agiz='duz', kirp=kirpma(t, .4))
        with zum(c, 1 + .05 * t, W / 2, H * .5):
            firtina(c, t, U, nesne=[tekne_n(t, 'gercekci', 700, 1360, 1.05, U, dol=0, ic=ic, olc=1.3)], olc=1.3, n=8)
            yagmur(c, t, 180, .55)
        vinyet(c, .5)
    elif t < e:
        halat_yakin(c, t, t - b)
    else:
        u = t - e
        dol = yum(ar(u, .15, .75))
        kx = yol_al(u, .3, 1.4, 560)
        ic = _ic_cek(t, 'gercekci', x=-150, cek=1 if u < .8 else 0, bak=(1, -.6), agiz='duz')
        with zum(c, 1.12 - .08 * yum(ar(u, 0, 1.5)), W / 2, H * .5):
            firtina(c, t, U, nesne=[tekne_n(t, 'gercekci', 620, 1360, .92, U, dol=dol, kx=kx, egim=-7 * dol, ic=ic, olc=1.3, serp=dol, sal=lp(1, .6, dol))],
                    kx=kx, olc=1.3, n=8)
            yagmur(c, t, 180, .55)
        vinyet(c, .5)


def s4(c, t, d, k):
    a, b = k('limana') - .35, k('Diğer') - .12
    if t < b:
        U = 880
        p = 1.3 * yum(ar(t, a, a + 1.8))
        f = lp(1, .45, yum(ar(t, a, a + 1.8)))
        kx = 700 + 520 * t
        fa = yum(ar(t, a - .2, a + .8))
        ic = _ic(t, 'gercekci', x=-150, poz='dur', bak=(1, -.2), agiz='gulumse' if t > a + .6 else 'duz')
        ns = [fener_n(t, 900, U + 6, .34, g=1, isin=1 - .6 * cl(p - .5), a=fa),
              tekne_n(t, 'gercekci', 500, 1330, .78, U, f, p, dol=1, kx=kx, egim=-6, ic=ic, olc=1.15, serp=.8 * f, sal=.7)]
        with zum(c, 1.04 + .04 * t / d, W / 2, H * .55):
            firtina(c, t, U, p, f, nesne=ns, kx=kx, olc=1.15, yansima=.6 * cl(p - .6), gunes_x=820)
            yr = 1 - cl(p / 1.1)
            yagmur(c, t, int(170 * yr), .5 * yr)
        vinyet(c, .45)
    else:
        u = t - b
        U = 980
        g = simsek_g(t, b + .35)
        ns = [tekne_n(t, 'karamsar', 340, 1150, .25, U, ic=_ic(t, 'karamsar', poz='yumruk', p=1, agiz='konus' if math.sin(t * 14) > 0 else 'uzgun')),
              tekne_n(t, 'iyimser', 740, 1210, .29, U, sarili=True, ic=_ic(t, 'iyimser', poz='ense', otur=1, goz='kapali', agiz='gulumse'))]
        with zum(c, 1.10 - .06 * u / max(.1, d - b), W / 2, H * .6):
            firtina(c, t, U, nesne=ns, sg=g, simsekler=[(g, 13, 560)])
            yagmur(c, t, 170, .55)
        parla(c, g)
        vinyet(c, .6)


SOZ = [('karamsar', 'KARAMSAR', 'rüzgârdan şikâyet eder.', '#C9D0E2', dict(dol=0)),
       ('iyimser', 'İYİMSER', 'değişmesini bekler.', '#FFE08A', dict(sarili=True)),
       ('gercekci', 'GERÇEKÇİ', 'yelkeni ona göre ayarlar.', '#FF9A6E', dict(dol=1))]


def s5(c, t, d, k):
    U = 1480
    with zum(c, 1 + .04 * t / d, W / 2, H * .6):
        firtina(c, t, U, 1.45, .2, yansima=.55, gunes_x=540, n=7, kx=120 * t)
    c.drawRect(skia.Rect(0, 0, W, H), by('#0B0E26', .40))
    c.drawRect(skia.Rect(0, 0, W, H), by('#000', 1, shader=rg(W / 2, 900, 900, [('#0B0E26', 0), ('#0B0E26', .35)])))
    isik(c, 540, 1350, 650, '#FFB27A', .30)
    c.drawCircle(540, 1350, 72, by('#FFE3BC', .45))
    t0s = [k('Karamsar') - .12, k('İyimser') - .12, k('Gerçekçi') - .12]
    y0, ara_ = 610, 300
    for i, (kim, ad, soz, renk, tk) in enumerate(SOZ):
        p = cik((t - t0s[i]) / .35)
        if p <= 0:
            continue
        aktif = 1.0 if (i == 2 or t < t0s[i + 1]) else .42
        yy = y0 + i * ara_
        with katman(c, p * aktif):
            _mini(c, t, kim, 170 - 30 * (1 - p), yy + 62, .19, **tk)
            yaz(c, ad, 318 + 30 * (1 - p), yy, 'siyah', 88, renk, 1, hiza='sol', golge=1)
            yaz(c, soz, 322 + 30 * (1 - p), yy + 76, 'egik', 54, '#FFF1DE', 1, hiza='sol', golge=1)
    q = cik((t - k('ayarlar') - .5) / .4)
    if q > 0:
        yaz(c, '— William Arthur Ward', W / 2, 1560, 'egik', 48, '#FFD08A', q, golge=1)
    vinyet(c, .35)


def _sabah(c, t, d):
    """gün doğumunda yelkeni dolu tekne (siluet) ve martılar"""
    U = 1060
    kx = 300 + 240 * t
    ns = [tekne_n(t, 'gercekci', lp(330, 620, t / d), 1250, .56, U, .25, 2, dol=1, kx=kx, egim=-3, sil=.82, ic=_ic(t, 'gercekci', poz='dur'), sal=.6)]
    firtina(c, t, U, 2, .25, nesne=ns, kx=kx, yansima=1, gunes_x=560, bulut=.45)
    for i in range(4):
        marti(c, 250 + 170 * i + 40 * t, 760 + 50 * math.sin(i * 2.3) - 12 * t, .95 - .14 * i, t, i * 1.4)
    vinyet(c, .35, '#4A3058')


def s6(c, t, d, k):
    a = k('Ama') - .12
    _sabah(c, t, d)
    c.drawRect(skia.Rect(0, 0, W, 900), by('#000', 1, shader=dg(0, 200, 0, 860, [('#2A1A3E', .55), ('#2A1A3E', 0)])))
    if t < a:
        buyuk(c, ['RÜZGÂRI', 'SEN SEÇEMEZSİN'], 470, t, .05, [120, 96], ['#FFFFFF', '#FFFFFF'])
    else:
        buyuk(c, ['YELKENİ', 'SEN AYARLARSIN'], 470, t, a, [120, 96], ['#FFFFFF', '#FFD08A'])


def s7(c, t, d, k):
    p = yum(t / .45)
    with katman(c, 1, bulan=10 * p):
        _sabah(c, t + 3.0, d + 3.0)
    c.drawRect(skia.Rect(0, 0, W, H), by('#1A1230', .72 * p))
    with katman(c, p):
        _mini(c, t, 'gercekci', W / 2 + 30, 640, .34, dol=1)
    buyuk(c, ['GÖNDER'], 860, t, .15, [170])
    buyuk(c, ['Fırtınadaki birine'], 960, t, .3, [66], ['#FFD08A'], ad='kalin')
    q = cik((t - .55) / .3)
    if q > 0:
        g = gen('Yeni sözler için takip et', 'sansb', 42) + 96
        with kon(c, W / 2, 1100, (.9 + .1 * q) * (1 + .02 * math.sin(t * 6))):
            c.drawRoundRect(skia.Rect(-g / 2, -56, g / 2, 36), 46, 46, by('#D42A3C', q))
            yaz(c, 'Yeni sözler için takip et', 0, 5, 'sansb', 42, '#FFFFFF', q)


SAHNELER = [dict(ciz=s0, bas=.05, son=.40), dict(ciz=s1, bas=.20, son=.35, gecis='siyah', gs=.35), dict(ciz=s2, bas=.18, son=.40, gecis='eri', gs=.35),
            dict(ciz=s3, bas=.18, son=.50, gecis='eri', gs=.35), dict(ciz=s4, bas=.10, son=.45), dict(ciz=s5, bas=.45, son=.80, gecis='siyah', gs=.6, altyazi=False),
            dict(ciz=s6, bas=.20, son=.45, gecis='eri', gs=.5), dict(ciz=s7, bas=.15, son=.20, gecis='eri', gs=.45)]
KUYRUK = 1.6
MAJOR = (4, 'limana')
YOGUNLUK = [(0, 0, .55), (0, 'yalnızca', .7), (1, 0, .45), (1, 'Neden', .6), (2, 0, .4), (2, 'Nasılsa', .5), (2, 'Ve', .35), (3, 0, .35), (3, 'Kalktı', .5),
            (3, 'yelkeni', .8), (4, 0, .7), (4, 'limana', .9), (4, 'Diğer', .4), (5, 0, .45), (5, 'Gerçekçi', .7), (5, -.2, .6), (6, 0, .9), (6, 'Ama', 1.0),
            (7, 0, .85), (7, -.1, .9)]
RUZGAR = [(0, 0, 2.0), (1, 0, 2.2), (2, 0, 1.8), (3, 0, 2.0), (3, 'yelkeni', 2.4), (4, 0, 1.8), (4, 'limana', .5), (4, 'Diğer', 1.6), (5, 0, .25), (6, 0, .2),
          (7, 0, .2)]
EFEKT = [(0, .10, 'gok', 1.0), (0, 0, 'dalga', .7), (0, 'fırtınaya', 'gok', .8, -.05), (1, 0, 'dalga', .6), (1, 'gökyüzüne', 'gok', .7, -.1), (1, 'Neden', 'gok', 1.0, .08),
         (2, 0, 'dalga', .6), (2, 'Ve', 'gum', .5), (3, 0, 'dalga', .6), (3, 'Kalktı', 'gum', .5), (3, 'halatı', 'halat', .8), (3, 'halatı', 'halat', .7, .31),
         (3, 'halatı', 'halat', .8, .62), (3, 'yelkeni', 'ters', .8, -1.0), (3, 'yelkeni', 'yelken', 1.1, .25), (4, 0, 'dalga', .8), (4, 'limana', 'can', .55),
         (4, 'Diğer', 'gok', .6, .3), (5, 0, 'gum', .6), (6, 0, 'marti', .5), (6, 'Ama', 'marti', .45, .3), (7, 0, 'gum', .5)]
