"""Hz. Musa ile Hızır (Kehf 60-82): sahneler. Hz. Musa, Hızır ve genç yardımcı gösterilmez; yolculuk eşya, iz ve manzarayla anlatılır."""
import math

import numpy as np
import skia

from . import sesler as S
from .cizim import by, cz, dg, rg, yl, kon, kar_renk, lp, cl, katman, egri, isik, yaz, ar, yum, gen, cik, gir, vinyet, kamera
from .kissa_sanat import *  # noqa: F401,F403
from .kissa_sanat import W, H, EKRAN

GECE = ['#060B20', '#13204C', '#3A4676']
AKSAM = ['#1B2B52', '#7A4A6A', '#F2A25C']
SAFAK = ['#2C4A78', '#C98A9A', '#FFD9A0']
GUNDUZ = ['#4F9BC4', '#A9D6DC', '#F6E7C4']
COL = ['#E9CF9C', '#EDBE80', '#DE9A5E']
FIRTINA = ['#0D121C', '#26303E', '#5A6470']
ALTIN, YESIL = '#F2C66B', '#7FD6A2'


# ------------------------------------------------------------------ kurgu yardımcıları
def kurgu(c, t, d, k, plan, ge=.7):
    """plan: [(an, fonk[, geçiş]), ...]; an: 0 ya da 'kelime' ya da ('kelime', sıra). fonk(c, u, dd): u çekim saniyesi"""
    A = [0.0 if p[0] == 0 else (k(*p[0]) if isinstance(p[0], tuple) else k(p[0])) - .12 for p in plan]
    j = max(i for i in range(len(A)) if A[i] <= t or i == 0)
    son = A[1:] + [d + 1.0]
    g = min(plan[j][2] if len(plan[j]) > 2 else ge, max(.05, (son[j] - A[j]) * .5))
    if j and t - A[j] < g:
        c.save()
        plan[j - 1][1](c, t - A[j - 1], son[j - 1] - A[j - 1])
        c.restore()
        with katman(c, yum((t - A[j]) / g)):
            plan[j][1](c, t - A[j], son[j] - A[j])
    else:
        c.save()
        plan[j][1](c, t - A[j], son[j] - A[j])
        c.restore()


def yak(c, u, dd, z0=1.0, z1=1.07, x=W / 2, y=H / 2, x1=None, y1=None):
    """yavaş kamera: (x, y) noktasına doğru"""
    p = yum(cl(u / max(.1, dd))) * .6 + cl(u / max(.1, dd)) * .4
    z = max(1.0, lp(z0, z1, p))  # kadraj hiçbir zaman sahnenin dışına taşmasın
    cx, cy = lp(x, x if x1 is None else x1, p), lp(y, y if y1 is None else y1, p)
    kamera(c, cl(cx, W / 2 / z, W - W / 2 / z), cl(cy, H / 2 / z, H - H / 2 / z), z)


def gun_dongu(g, gunduz):
    """g: 0 gece, .5 alacakaranlık, 1 gündüz"""
    if g < .5:
        return [kar_renk(a, b, g * 2) for a, b in zip(GECE, AKSAM)]
    return [kar_renk(a, b, g * 2 - 1) for a, b in zip(AKSAM, gunduz)]


def haklar(c, kalan, p=1.0, u=9.0, y=120):
    """üç sabır yıldızı; kalan: yanan sayısı, son sönen u saniye önce"""
    with katman(c, p):
        yaz(c, 'SABIR', W / 2, y + 86, 'sansb', 25, '#FFFFFF', .72, golge=1, aralik=7)
        for i in range(3):
            x = W / 2 + (i - 1) * 96
            yan = 1.0 if i < kalan else (1 - yum(u / .9) if i == kalan else 0.0)
            c.save()
            c.translate(x, y)
            if yan > .02:
                isik(c, 0, 0, 120, ALTIN, .6 * yan)
            yildiz8(c, 29, kar_renk('#4B5468', ALTIN, yan), 1, dolu=True)
            yildiz8(c, 38, kar_renk('#6A7488', ALTIN, yan), .8, 2)
            if i == kalan and u < 1.6:
                for q in range(9):
                    a = q * .7 + i
                    r = 26 + 90 * cik(u / 1.6)
                    c.drawCircle(r * math.cos(a), r * math.sin(a) + 40 * u * u, 4 * (1 - u / 1.6), by(ALTIN, 1 - u / 1.6))
            c.restore()


def halk(*l, s=.62, y=-118):
    def f(c):
        for x, r, b in l:
            with kon(c, x, y):
                insan(c, r, b, s=s)
    return f


BALIKCI = halk((-235, '#6E4A5E', 'sarik'), (-120, '#2F6B6B', 'acik'), (255, '#8A5A2B', 'sarik'))


def YUK(c):
    """güvertede yalnız yük: Hz. Musa ile Hızır'ın bindiği gemide hiç insan gösterilmez (figürler onlarla karıştırılmasın)"""
    for x, s in ((-300, 1.0), (-252, .8), (-206, .95), (300, .9)):
        with kon(c, x, -112, s):
            c.drawPath(yl('M -22 0 C -40 -40 -34 -74 -12 -84 L -13 -98 L 13 -98 L 12 -84 C 34 -74 40 -40 22 0 Z'), by('#000', 1, shader=dg(-34, 0, 34, 0, ['#6E3A22', '#C4784A', '#7E4528'], [0, .55, 1])))
            c.drawLine(-28, -52, 28, -52, cz('#4A2414', 3, .5))
    for x, r in ((-120, '#B99A66'), (-66, '#A5834E'), (235, '#B99A66')):
        with kon(c, x, -112):
            c.drawPath(yl('M -34 0 C -44 -34 -28 -56 -10 -58 L -14 -70 L 14 -70 L 10 -58 C 28 -56 44 -34 34 0 Z'), by('#000', 1, shader=dg(-36, 0, 36, 0, [kar_renk(r, '#3A2413', .5), r])))


# ------------------------------------------------------------------ çekimler: deniz ve gemi
def ck_gemi(pal=AKSAM, gx=940, gy=742, s=.86, z=(1.0, 1.12), hava=None, delik=0, yama=0, gun=(1480, 640), su=('#8A5A6E', '#101E3A'), kisi=YUK, dalga=1.0, yol=0,
            ay_=False, isl=None):
    def f(c, u, dd):
        yak(c, u, dd, *z, y=H * .56)
        gok(c, pal, [0, .42, .66])
        if pal in (GECE, AKSAM, FIRTINA):
            yildizlar(c, u, .9 if pal is GECE else .4 if pal is AKSAM else 0)
        if ay_:
            ay(c, *gun)
        elif gun:
            gunes(c, *gun, 58)
        bulutlar(c, u, kar_renk(pal[1], '#FFFFFF', .35 if pal is not FIRTINA else .08), .55 if pal is not FIRTINA else .95, 6, 60, 400, tohum=2)
        daglar(c, 690, 90, kar_renk(pal[1], pal[0], .5), tohum=3, kay=u * 3)
        deniz(c, u, 684, ust=su[0], alt=su[1], parla=(gun[0], '#FFE3B0', .7) if gun else None, gen_=dalga, kat=5, y1=800)
        with kon(c, gx + yol * u, gy + 7 * math.sin(u * 1.1) * dalga, s, 1.4 * math.sin(u * .8 + .6) * dalga):
            gemi(c, u, delik=delik(u) if callable(delik) else delik, yama=yama, insanlar=kisi, su=1)
        c.save()
        c.translate(0, 0)
        deniz(c, u + 3, gy + 26 * s, ust=kar_renk(su[0], su[1], .35), alt=su[1], kat=6, gen_=1.2 * dalga, parla=(gun[0], '#FFE3B0', .6) if gun else None)
        c.restore()
        vinyet(c, .5)
    return f


def ck_govde(an=None, dolu=0.0, yama=None, pal=AKSAM, su=('#5F5470', '#0E1A33'), z=(1.0, 1.10), kisi=YUK):
    """gövdeye yakın çekim: an saniyesinde tahta sökülür"""
    def f(c, u, dd):
        yak(c, u, dd, *z, x=W * .52, y=H * .5)
        gok(c, pal, [0, .4, .8])
        bulutlar(c, u, kar_renk(pal[1], '#FFFFFF', .3), .5, 4, 0, 240, tohum=4)
        dl = dolu if an is None else max(dolu, cik((u - an) / .30))
        sars = 0 if an is None or u < an else 10 * math.exp(-(u - an) * 5) * math.sin(u * 60)
        with kon(c, 720 + sars, 640 + 9 * math.sin(u * 1.1), 2.15, 1.2 * math.sin(u * .8)):
            gemi(c, u, delik=dl, yama=0 if yama is None else cl((u - yama) / 1.6), insanlar=kisi)
        if an is not None and u > an:  # fırlayan tahta ve kıymık
            v = u - an
            x, y = 980 + 520 * v, 560 - 420 * v + 620 * v * v
            if v < 1.8:
                with kon(c, x, y, 2.0, 260 * v):
                    c.drawRoundRect(skia.Rect(-78, -13, 78, 13), 4, 4, by('#C98F55'))
                    c.drawRoundRect(skia.Rect(-78, -13, 78, 13), 4, 4, cz('#5C3416', 3))
                r = np.random.default_rng(6)
                for i in range(16):
                    a, b, q = r.random(3)
                    c.drawCircle(980 + (a - .5) * 900 * v, 560 - (260 + 420 * b) * v + 900 * v * v, 3 + 7 * q, by('#E0B27A', cl(1.4 - v)))
        deniz(c, u, 742, ust=su[0], alt=su[1], kat=6, gen_=1.5)
        if dl > .5 and yama is None:
            for i in range(10):
                x = 930 + i * 13 + 6 * math.sin(u * 9 + i)
                q = (u * 1.7 + i * .37) % 1
                c.drawCircle(x, 590 + 170 * q * q, 7 + 6 * q, by('#DDF1F2', .55 * (1 - q)))
        vinyet(c, .6)
    return f


def ck_ambar(c, u, dd):
    """geminin içi: delikten giren su"""
    sars = 5 * math.sin(u * 13) * math.exp(-u * .8)
    yak(c, u, dd, 1.05, 1.16, y=H * .52)
    c.translate(sars, 0)
    c.rotate(1.2 * math.sin(u * .9))
    c.drawRect(skia.Rect(-200, -200, W + 200, H + 200), by('#1A0F0A'))
    for j in range(10):
        y = j * 122 - 60
        c.drawRect(skia.Rect(-200, y, W + 200, y + 116), by('#000', 1, shader=dg(0, y, 0, y + 116, ['#4B2D1A', '#2C190E'])))
        c.drawLine(-200, y + 118, W + 200, y + 118, cz('#0D0705', 7))
    for x in (150, 640, 1290, 1770):
        c.drawPath(egri([(x, -80), (x + 34, 400), (x - 10, 1200)]), cz('#24140B', 74))
        c.drawPath(egri([(x - 22, -80), (x + 12, 400), (x - 32, 1200)]), cz('#6A4327', 10, .6))
    dl = yl('M -210 -90 L -140 -118 L -50 -84 L 40 -122 L 130 -92 L 224 -108 L 200 6 L 236 84 L 118 100 L 20 78 L -80 112 L -176 86 L -240 100 L -196 2 Z')
    with kon(c, 960, 420):
        c.save()
        c.clipPath(dl, True)
        c.drawRect(skia.Rect(-260, -140, 260, 140), by('#000', 1, shader=dg(0, -120, 0, 120, ['#BFE6EC', '#3C8CA3'])))
        for i in range(4):
            c.drawPath(egri([(-260, 10 + i * 30 + 12 * math.sin(u * 2 + i)), (0, 26 + i * 30 - 10 * math.sin(u * 2 + i)), (260, 10 + i * 30)]), cz('#E9FBFC', 5, .5))
        c.restore()
        isik(c, 0, 0, 760, '#A9E3EE', .5)
        c.drawPath(dl, cz('#D7A469', 9))
    for i in range(60):
        q = (u * 1.25 + i * .618) % 1
        x = 960 + ((i * 37) % 300 - 150) * (.6 + 1.1 * q)
        c.drawCircle(x, 500 + 520 * q ** 1.7, 13 * (1 - .4 * q) + (i % 5), by('#D9F3F6', .50))
    c.save()
    c.resetMatrix()
    s_ = 1040 - 190 * cl(u / max(dd, 1))
    deniz(c, u * 1.6, s_, ust='#5FA7B5', alt='#12313F', kat=5, gen_=1.3, kopuk=.5)
    c.restore()
    vinyet(c, .85)


def ck_ufuk(pal=SAFAK, su=('#7E93A8', '#1B3550'), gun=(960, 620), y0=660, dalga=.6, yazi=None):
    def f(c, u, dd):
        yak(c, u, dd, 1.0, 1.08, y=H * .55)
        gok(c, pal, [0, .4, .64])
        if pal is GECE:
            yildizlar(c, u, 1, 260)
            ay(c, *gun)
        else:
            gunes(c, *gun, 52)
        bulutlar(c, u, kar_renk(pal[2], '#FFFFFF', .3), .5, 5, 120, 440, tohum=6)
        deniz(c, u, y0, ust=su[0], alt=su[1], gen_=dalga, parla=(gun[0], '#FFF0CC', .9))
        vinyet(c, .45)
    return f


def iki_deniz(c, u, dd, nokta=None, kara=False):
    """kuş bakışı: iki ayrı renkte denizin birleştiği çizgi"""
    yak(c, u, dd, 1.22, 1.02)
    if u < 0:
        u = 0
    c.drawRect(skia.Rect(-100, -100, W + 100, H + 100), by('#000', 1, shader=dg(0, 0, W * .6, H, ['#3FB8B0', '#1F8C94'])))
    sin_ = [(1020 + 130 * math.sin(y * .0052 + .6) + 26 * math.sin(y * .021 + u * .7), y) for y in range(-120, H + 160, 40)]
    p = egri(sin_)
    p.lineTo(W + 200, H + 160)
    p.lineTo(W + 200, -120)
    p.close()
    c.drawPath(p, by('#000', 1, shader=dg(W * .5, 0, W, H, ['#1B4C8C', '#0E2A5C'])))
    r = np.random.default_rng(9)
    for i in range(150):
        x, y, q, f_ = r.random(4)
        xx, yy = x * W * 1.1 - 90, (y * H * 1.2 + u * 14 * (1 if x < .5 else -1)) % (H * 1.2) - 90
        L = 26 + 46 * q
        a = .10 + .22 * max(0, math.sin(u * 1.3 + f_ * 6.28))
        c.drawArc(skia.Rect.MakeXYWH(xx, yy, L, L * .42), 200, 140, False, cz('#FFFFFF', 2.6, a))
    for j, (al, kal) in enumerate(((.20, 46), (.45, 20), (.9, 6))):
        c.drawPath(egri([(x + 9 * math.sin(y * .05 + u * 1.4 + j), y) for x, y in sin_]), cz('#F3FFFB', kal, al, bulan=(12, 4, 0)[j]))
    if nokta is not None and u > nokta:
        q = u - nokta
        x, y = 1010 + 130 * math.sin(560 * .0052 + .6), 560
        isik(c, x, y, 420, '#FFE08A', .8 * cl(q / .8))
        for i in range(3):
            w = (q * .45 + i / 3) % 1
            c.drawCircle(x, y, 20 + 200 * w, cz('#FFF1C2', 5 * (1 - w), (1 - w) * cl(q / .6)))
        with kon(c, x, y, cik(q / .6)):
            yildiz8(c, 26, '#FFF1C2', 1, dolu=True)
    vinyet(c, .55)


# ------------------------------------------------------------------ çekimler: kara
def ck_col(pal=COL, renk=('#E2AC6C', '#B06F3E'), izler=0.0, ters=False, gun=(1420, 380), hizli=0, asali=False, cift=True, tohum=2, gecelik=False):
    """kum tepeleri; izler>0: saniyede beliren ayak izi sayısı"""
    def f(c, u, dd):
        yak(c, u, dd, 1.0, 1.09, y=H * .60)
        p2 = pal
        if hizli:  # gün-gece döngüsü
            fz = (u * hizli) % 1
            g = .5 + .5 * math.cos(fz * 6.28)
            p2 = gun_dongu(g, COL)
            gok(c, p2, [0, .4, .7])
            yildizlar(c, u, 1 - g)
            a = fz * 6.28 - math.pi / 2
            gunes(c, 960 + 1000 * math.sin(fz * 6.28), 760 - 600 * math.cos(fz * 6.28), 54)
            ay(c, 960 - 1000 * math.sin(fz * 6.28), 760 + 600 * math.cos(fz * 6.28), 42)
            kr = [kar_renk(kar_renk(q, '#1A2148', .72), q, g) for q in renk]
        else:
            gok(c, p2, [0, .4, .7])
            kr = [kar_renk(q, '#1A2148', .70) for q in renk] if gecelik else renk
            if gecelik:
                yildizlar(c, u, 1, 240)
                ay(c, *gun)
            else:
                gunes(c, *gun, 56)
                bulutlar(c, u, '#FFF3DC', .35, 3, 60, 300, tohum=7)
        daglar(c, 640, 150, kar_renk(kr[1], p2[1], .55), tohum=8, puruz=.7, kay=u * 2)
        kumul(c, 720, 130, kar_renk(kr[0], p2[1], .35), kar_renk(kr[1], p2[1], .3), tohum + 1, kay=u * 5)
        kumul(c, 830, 120, kr[0], kr[1], tohum, kay=u * 8)
        c.drawRect(skia.Rect(-50, 960, W + 50, H + 60), by('#000', 1, shader=dg(0, 900, 0, H + 60, [(kr[1], 0), (kar_renk(kr[1], '#3A2014', .35), 1)])))
        if izler:
            n = 26
            for i in range(n):
                q = i / (n - 1)
                yer = (1 - q) if ters else q
                yy = 965 - 262 * yer ** .62
                olc = lp(1.55, .26, yer ** .62)
                orta = 960 + 250 * math.sin(yer * 3.4) * (1 - yer * .35)
                bel = cl(u * izler - i)
                if bel <= 0:
                    continue
                for z, on in ((-1, 0), (1, 1)) if cift else ((0, 0),):
                    sol = (i + on) % 2 == 0
                    with kon(c, orta + z * 105 * olc + (-26 if sol else 26) * olc, yy, olc, (180 if ters else 0) + 14 * math.cos(yer * 3.4)):
                        c.scale(1, .62)
                        if ters:
                            isik(c, 0, 0, 70, '#FFE6A8', .5 * bel * max(0, 1 - (u * izler - i) / 6))
                        ayak_izi(c, sol, kar_renk(kr[1], '#2A130A', .55), .75 * bel)
        if asali:
            with kon(c, 1380, 960, .95):
                isik(c, -10, -240, 330, '#FFE6A8', .35)
                asa(c)
        vinyet(c, .5)
    return f


def kaya_ciz(c, isikl=0.0, yosun=0.0, t=0.0):
    """deniz kıyısında büyük kaya; tabanı (0,0), ~760x430"""
    g = yl('M -400 10 C -420 -70 -360 -150 -300 -190 C -280 -290 -200 -340 -120 -350 C -60 -420 60 -430 130 -380 C 230 -370 300 -290 320 -210 C 400 -160 420 -60 400 10 Z')
    if isikl > .02:
        isik(c, 0, -240, 760, '#FFE08A', .7 * isikl)
    c.drawPath(g, by('#000', 1, shader=dg(-400, -400, 380, 20, ['#A9A3B4', '#6D6880', '#3A3850'], [0, .45, 1])))
    c.save()
    c.clipPath(g, True)
    for d, r, a in (('M -300 -190 L -120 -350 L -60 -190 L -190 -60 Z', '#C9C4D2', .35), ('M -60 -190 L -120 -350 L 130 -380 L 90 -200 Z', '#E2DDE6', .30),
                    ('M 90 -200 L 130 -380 L 320 -210 L 230 -70 Z', '#2C2A40', .35), ('M -190 -60 L -60 -190 L 90 -200 L 230 -70 L 30 20 Z', '#4A4760', .45)):
        c.drawPath(yl(d), by(r, a))
    doku(c, skia.Rect(-430, -440, 430, 20), .45, 1.4)
    if yosun > .01:
        r = np.random.default_rng(12)
        for i in range(70):
            x, q = r.random() * 760 - 380, r.random()
            if q < yosun:
                c.drawCircle(x, -20 - 260 * r.random(), 16 + 26 * r.random(), by('#4E9A58', .35, bulan=6))
    c.restore()
    if yosun > .01:
        r = np.random.default_rng(13)
        for i in range(34):
            x, q, h = r.random() * 940 - 470, r.random(), 26 + 60 * r.random()
            b = cl(yosun * 1.6 - q * .6)
            if b > 0:
                c.drawPath(egri([(x, 12), (x + 5, -h * .5 * b), (x + 16 * math.sin(t * 1.2 + i), -h * b)]), cz(kar_renk('#3F7D45', '#9CCB6E', q), 7))


def ck_kaya(pal=GECE, isikl=None, yosun=None, sepetli=False, sicra=None, balik_ic=True, gun=(1500, 250), su=('#33508A', '#0A1430'), z=(1.0, 1.1), gemi_uzak=False):
    def f(c, u, dd):
        yak(c, u, dd, *z, x=W * .47, y=H * .56)
        gok(c, pal, [0, .42, .7])
        if pal is GECE:
            yildizlar(c, u, 1, 240)
            ay(c, *gun)
        else:
            gunes(c, *gun, 56)
            bulutlar(c, u, '#FFE9D0', .5, 5, 80, 360, tohum=3)
        deniz(c, u, 640, ust=su[0], alt=su[1], parla=(gun[0], '#FFF0CC', .8), gen_=.8)
        zm = '#3B3550' if pal is GECE else '#C99C6C'
        c.drawPath(egri([(-80, 900), (200, 850), (620, 846), (1000, 900), (1260, 1000), (1330, 1160), (-80, 1160)], True), by('#000', 1, shader=dg(0, 840, 0, H, [kar_renk(zm, '#FFFFFF', .12), kar_renk(zm, '#000000', .45)])))
        with kon(c, 620, 890):
            kaya_ciz(c, 0 if isikl is None else isikl(u), 0 if yosun is None else yosun(u), u)
        if sepetli:
            with kon(c, 1010, 838, .62):
                sepet(c, False)
                if balik_ic and (sicra is None or u < sicra):
                    with kon(c, 14, -4 + 5 * math.sin(u * 3), 1.0, -28 + 5 * math.sin(u * 9) * (1 if sicra else .2)):
                        balik(c, u, hiz=3)
                sepet(c)
            if sicra is not None and u > sicra:
                v = u - sicra
                x, y = 1010 + 430 * v, 800 - 560 * v + 640 * v * v
                if y < 880 or v < .5:
                    with kon(c, x, y, .72, math.degrees(math.atan2(-560 + 1280 * v, 430))):
                        balik(c, u, hiz=16)
                v2 = v - .98
                if v2 > 0:
                    for i in range(22):
                        a = -math.pi * (i + .5) / 22
                        q = 300 * v2
                        c.drawCircle(1435 + q * math.cos(a) * (.5 + (i % 4) * .22), 866 + q * math.sin(a) * (1.1 + (i % 3) * .5) + 520 * v2 * v2, 6 + i % 5, by('#E2F4FF', cl(1.1 - v2)))
                    for i in range(3):
                        w = v2 * .6 - i * .16
                        if 0 < w < 1:
                            c.drawOval(skia.Rect(1435 - 300 * w, 872 - 62 * w, 1435 + 300 * w, 872 + 62 * w), cz('#E2F4FF', 6 * (1 - w), .8 * (1 - w)))
        vinyet(c, .55)
    return f


def ck_balik_yolu(c, u, dd):
    """sularda ışıklı yol"""
    yak(c, u, dd, 1.0, 1.06)
    su_alti(c, u, '#1F7C93', '#04121F')
    x = -160 + (W + 420) * yum(cl(u / max(1.2, dd * .95)))
    P = [(q, 560 + 90 * math.sin(q * .0042 + .5)) for q in range(-300, int(x) + 1, 40)]
    if len(P) > 2:
        yol = egri(P)
        for kal, a, bl in ((190, .16, 26), (120, .22, 12), (62, .30, 5)):
            c.drawPath(yol, cz('#C8FBF6', kal, a, bulan=bl))
        for i in range(0, len(P), 2):
            q = (u * .8 + i * .13) % 1
            c.drawCircle(P[i][0], P[i][1] - 90 * q, 5 + 4 * (i % 3), by('#EFFFFE', .55 * (1 - q)))
    y = 560 + 90 * math.sin(x * .0042 + .5)
    with kon(c, x, y, 1.05, 14 * math.cos(x * .0042 + .5)):
        isik(c, 0, 0, 300, '#FFE9B0', .5)
        balik(c, u, hiz=13)
    vinyet(c, .6)


def ck_sofra(c, u, dd):
    """boş sepet ve sofra bezi, öğle sıcağı"""
    yak(c, u, dd, 1.0, 1.10, y=H * .62)
    gok(c, ['#F4DDA9', '#F1C98A', '#E2A364'], [0, .4, .7])
    gunes(c, 1500, 210, 74, '#FFF4CF', '#FFD98A')
    kumul(c, 650, 120, '#E9BD80', '#C98B52', 4, kay=u * 4)
    c.drawRect(skia.Rect(-50, 690, W + 50, H + 80), by('#000', 1, shader=dg(0, 690, 0, H, ['#DFA768', '#A9683A'])))
    c.drawPath(yl('M 420 960 C 640 880 1120 870 1400 930 L 1520 1040 C 1180 1090 640 1090 380 1050 Z'), by('#EFE2C6'))
    c.drawPath(yl('M 470 966 C 680 902 1100 892 1370 944 L 1450 1020 C 1160 1062 680 1064 440 1032 Z'), cz('#C8392F', 5, .55))
    for x, r in ((760, 60), (880, 52)):
        c.drawOval(skia.Rect(x - r, 962, x + r, 1012), by('#C98A47'))
        c.drawOval(skia.Rect(x - r + 8, 962, x + r - 8, 998), by('#E4B06A'))
    with kon(c, 1180, 800, .82, 4):
        sepet(c, False)
        sepet(c)
    vinyet(c, .45)


def ck_dalgin_kaya(c, u, dd):
    """görünenin altı: suyun üstünde küçük kaya, altında kocaman gövde"""
    yak(c, u, dd, 1.12, 1.0, y=H * lp(.40, .52, cl(u / dd)))
    gok(c, SAFAK, [0, .25, .42], H)
    gunes(c, 1450, 330, 46)
    c.drawPath(yl('M 820 440 C 850 370 900 320 960 312 C 1040 320 1080 380 1110 440 Z'), by('#000', 1, shader=dg(820, 300, 1110, 440, ['#B9B2C2', '#565168'])))
    c.save()
    c.clipRect(skia.Rect(-100, 436, W + 100, H + 200))
    c.translate(0, 430)
    c.scale(1, .75)
    su_alti(c, u, '#2A8096', '#05182A', .16)
    c.restore()
    p = yl('M 820 440 C 700 520 600 600 560 740 C 540 900 640 1010 800 1060 C 960 1100 1160 1090 1290 1010 C 1420 920 1440 760 1360 640 C 1290 540 1190 500 1110 440 Z')
    a = cl(u / 1.6)
    c.drawPath(p, by('#000', a, shader=dg(560, 440, 1400, 1080, ['#5E7F96', '#234055', '#0B1D2E'])))
    c.save()
    c.clipPath(p, True)
    for d_, r_, q in (('M 820 440 L 660 640 L 860 760 L 980 520 Z', '#8FB4C4', .28), ('M 980 520 L 860 760 L 1100 860 L 1230 600 Z', '#12293B', .35), ('M 860 760 L 660 640 L 640 940 L 880 1040 Z', '#3C6479', .3)):
        c.drawPath(yl(d_), by(r_, q * a))
    c.restore()
    c.drawPath(egri([(x, 438 + 5 * math.sin(x * .02 + u * 2)) for x in range(-40, W + 80, 60)]), cz('#EAFBFF', 5, .8))
    vinyet(c, .5)


def ck_topac(devril=None, pal=AKSAM, yatik=False, renk='#B9805A', kararma=0.0, z=(1.0, 1.12)):
    """kapı önünde dönen topaç; devril saniyesinde yavaşlayıp düşer"""
    def f(c, u, dd):
        yak(c, u, dd, *z, x=W * .5, y=H * .60)
        gok(c, pal, [0, .35, .62])
        daglar(c, 560, 90, kar_renk(pal[1], '#1A1630', .45), tohum=6)
        with kon(c, 330, 720, 1.55):
            ev(c, 280, 260, renk='#A97B58', kapi=.0 if not yatik else 1, pencere=.8 if not yatik else 0, tohum=1, gece=.35)
        with kon(c, 1660, 700, 1.3):
            ev(c, 260, 230, renk='#9A7156', kapi=1, pencere=0, tohum=2, gece=.4)
        c.drawRect(skia.Rect(-60, 690, W + 60, H + 80), by('#000', 1, shader=dg(0, 690, 0, H, [kar_renk(renk, pal[1], .35), kar_renk(renk, '#241418', .62)])))
        if not yatik:
            zemin_isik(c, 640, 800, 620, 170, '#FFB865', .40)
        v = 9.9 if yatik else (-1 if devril is None else u - devril)
        yavas = 1 if v < -1.2 else cl(-v / 1.2) * .9 + .1
        faz = u * 21 if v < -1.2 else (21 * (u - .5 * max(0, v + 1.2) ** 2 / 1.3) if v < 0 else 0)
        eg = 5 * math.sin(u * 5) if v < -1.2 else (lp(5, 20, cl(1 + v / 1.2)) * math.sin(u * 7) if v < 0 else lp(18, 74, yum(cl(v / .55))) + 5 * math.exp(-v * 3) * math.sin(v * 16))
        x, y = 1010 + (26 * math.sin(u * 2.1) if v < 0 else 20), 930
        c.drawOval(skia.Rect(x - 130, y - 20, x + 170, y + 30), by('#120A12', .45, bulan=14))
        if v < 0:
            for i in range(3):
                c.drawOval(skia.Rect(x - 90 - 34 * i, y - 14 - 6 * i, x + 90 + 34 * i, y + 14 + 6 * i), cz('#F6DDB0', 2.5, .20 * yavas))
        with kon(c, x, y, 1.55):
            topac(c, faz, eg)
        kr = kararma if v < 0 else max(kararma, .55 * cl(v / 1.4))
        if yatik:
            kr = kararma
        if kr:
            c.drawRect(skia.Rect(-200, -200, W + 200, H + 200), by('#070A18', kr))
            isik(c, x + 40, y - 60, 420, '#FFD9A0', .22)
        r = np.random.default_rng(5)
        for i in range(34):  # rüzgârla toz
            a, b, q = r.random(3)
            c.drawCircle((a * 2300 + u * (90 + 160 * q)) % 2300 - 180, 660 + 380 * b + 14 * math.sin(u * 2 + i), 1.5 + 3 * q, by('#F4DDB4', .28))
        vinyet(c, .7)
    return f


SEHIR = [(150, 720, 250, 300, '#C39468', 0, 1), (400, 700, 230, 210, '#D2A878', 1, 2), (630, 712, 260, 340, '#B98A62', 0, 3), (900, 700, 220, 240, '#CFA272', 1, 4),
         (1130, 716, 270, 290, '#C39468', 0, 5), (1400, 700, 230, 220, '#B98A62', 1, 6), (1650, 718, 270, 330, '#D2A878', 0, 7), (1880, 700, 220, 230, '#C39468', 1, 8)]


def sehir_ciz(c, u, kapi, pencere, gece=.3):
    for i, (x, y, w, h, r, kb, th) in enumerate(SEHIR):
        with kon(c, x, y + 40, 1.0):
            ev(c, w, h, r, kapi(i) if callable(kapi) else kapi, pencere(i) if callable(pencere) else pencere, bool(kb), th, gece)


def ck_sehir(kapi=1.0, pencere=1.0, pal=AKSAM, z=(1.0, 1.08), x=W / 2, gece=.35, halki=False, x1=None):
    def f(c, u, dd):
        yak(c, u, dd, *z, x=x, y=H * .56, x1=x1)
        gok(c, pal, [0, .4, .7])
        yildizlar(c, u, .6 if pal is AKSAM else 1)
        if pal is GECE:
            ay(c, 1500, 190)
        daglar(c, 600, 150, kar_renk(pal[1], '#171433', .5), tohum=11)
        with kon(c, 60, 760, 1.1):
            hurma(c, 420, u, '#2A4A3A', 2)
        with kon(c, 1310, 740, .9):
            hurma(c, 460, u + 1, '#2A4A3A', 3)
        kp = (lambda i: kapi(i, u)) if callable(kapi) else kapi
        pn = (lambda i: pencere(i, u)) if callable(pencere) else pencere
        sehir_ciz(c, u, kp, pn, gece)
        c.drawRect(skia.Rect(-60, 750, W + 60, H + 80), by('#000', 1, shader=dg(0, 750, 0, H, [kar_renk('#B9805A', pal[1], .4), '#2B1A22'])))
        if halki:
            for i, (xx, r, b) in enumerate(((470, '#6E4A5E', 'ortu'), (555, '#8A5A2B', 'sarik'), (640, '#46663F', 'acik'), (1190, '#2F6B6B', 'ortu'), (1285, '#7A3E3A', 'sarik'), (1375, '#5B4B7A', 'sarik'), (1460, '#8A5A2B', 'acik'))):
                with kon(c, xx, 850 + 16 * (i % 2)):
                    insan(c, kar_renk(r, '#171433', gece), b, s=.95, oturan=True)
        vinyet(c, .55)
    return f


def ck_kapi(kapan=0.6, pal=AKSAM, tohum=1, renk='#C39468', x=0):
    """tek kapıya yakın: ışık kapanır"""
    def f(c, u, dd):
        yak(c, u, dd, 1.0, 1.09, y=H * .55)
        gok(c, pal, [0, .4, .8])
        k = 1 if kapan is None else cl(gir((u - kapan) / .38, 2))
        sars = 0 if kapan is None or u < kapan + .38 else 9 * math.exp(-(u - kapan - .38) * 9) * math.sin(u * 70)
        with kon(c, 960 + x + sars, 1010, 4.3):
            ev(c, 420, 300, renk, k, 1 - k, False, tohum, .30)
        c.drawRect(skia.Rect(-60, 1000, W + 60, H + 80), by('#3A2430'))
        if k < 1:
            zemin_isik(c, 960 + x - 300, 1030, 640, 110, '#FFC46B', .6 * (1 - k))
        c.drawRect(skia.Rect(-60, -60, W + 60, H + 60), by('#080A1C', .42 * k))
        vinyet(c, .75)
    return f


def ck_duvar(dogrul=None, eg=13.0, pal=AKSAM, cocuklar=0.0, z=(1.0, 1.08), gece=.25, yikil=None, yikik=False, soguk=False):
    def f(c, u, dd):
        yak(c, u, dd, *z, x=W * .5, y=H * .60)
        gok(c, pal, [0, .4, .72])
        yildizlar(c, u, .5 if pal is AKSAM else 0)
        if pal not in (AKSAM, FIRTINA):
            gunes(c, 1540, 300, 52)
            bulutlar(c, u, '#FFFFFF', .5, 4, 60, 300, tohum=9)
        daglar(c, 640, 130, kar_renk(pal[1], '#2A2444', .35), tohum=12)
        for i in (0, 1, 5, 6, 7):
            xx, y, w, h, r, kb, th = SEHIR[i]
            with kon(c, xx + (-60 if i < 2 else 60), y + 50, .92):
                ev(c, w, h, r, 1, .55 if gece > .1 else 0, bool(kb), th, gece)
        c.drawRect(skia.Rect(-60, 770, W + 60, H + 80), by('#000', 1, shader=dg(0, 770, 0, H, [kar_renk('#C4905F', pal[1], .25), kar_renk('#6B4030', '#1A1024', gece * 1.6)])))
        q = 0 if dogrul is None else yum((u - dogrul) / 1.7)
        a = lp(eg, 0, q) + (0 if dogrul is None or q > 0 else .7 * math.sin(u * 2.4))
        with kon(c, 930, 930, 1.55):
            c.drawOval(skia.Rect(-300, -22, 340, 26), by('#120A12', .38, bulan=12))
            duvar(c, a, 1 - q if eg else 0)
        if dogrul is not None and 0 < u - dogrul < 3.4:
            v = u - dogrul
            isik(c, 930, 700, 820, '#FFE3A0', .55 * math.sin(math.pi * cl(v / 3.4)))
            r = np.random.default_rng(8)
            for i in range(44):
                b, g, h = r.random(3)
                c.drawCircle(560 + 760 * b, 930 - 500 * g * cl(v / 2) - 40 * v * h, 2 + 4 * h, by('#FFF0C8', .7 * (1 - v / 3.4)))
        if cocuklar:
            for i, (xx, r, b, s) in enumerate(((372, '#4F8A86', 'acik', .98), (478, '#C07A3E', 'acik', .84))):
                with kon(c, xx, 905):
                    insan(c, r, b, s=s * cocuklar, oturan=True)
        if soguk:
            c.drawRect(skia.Rect(-60, -60, W + 60, H + 60), by('#22304A', .45))
        vinyet(c, .55)
    return f


def ck_yeralti(c, u, dd):
    """kamera duvarın altına iner: sandık"""
    p = yum(cl(u / 2.2))
    kamera(c, W / 2, H * .5 + 430 * p, lp(1.0, 1.12, cl(u / dd)))
    gok(c, GUNDUZ, [0, .4, .7])
    gunes(c, 1540, 260, 52)
    c.drawRect(skia.Rect(-200, 760, W + 200, 2000), by('#000', 1, shader=dg(0, 760, 0, 1500, ['#B98050', '#6B4028', '#2A1712'], [0, .25, 1])))
    r = np.random.default_rng(3)
    for i in range(70):
        x, y, q = r.random(3)
        c.drawOval(skia.Rect.MakeXYWH(x * 2200 - 140, 800 + 760 * y, 24 + 70 * q, 16 + 36 * q), by('#8A6248' if q > .5 else '#4A2C20', .55))
    c.drawPath(yl('M 700 1270 C 720 1120 860 1060 970 1060 C 1100 1060 1220 1130 1240 1270 Z'), by('#1B0E0A'))
    with kon(c, 930, 772, 1.35):
        duvar(c, 0, 0)
    for i, (xx, q, b, s) in enumerate(((440, '#4F8A86', 'acik', .72), (530, '#C07A3E', 'acik', .62))):
        with kon(c, xx, 790):
            insan(c, q, b, s=s, oturan=True)
    with kon(c, 970, 1268, 1.25):
        sandik(c, 0, cl((u - 1.2) / 1.0), u)
    vinyet(c, .35)


def ck_agac(c, u, dd):
    """ulu bir zeytin ağacı: iyi bir babanın hatırası"""
    yak(c, u, dd, 1.0, 1.08, y=H * .55)
    gok(c, SAFAK, [0, .4, .72])
    gunes(c, 960, 560, 80)
    kumul(c, 760, 110, '#A98458', '#5B4032', 9)
    c.drawRect(skia.Rect(-60, 840, W + 60, H + 80), by('#4A3530'))
    c.drawPath(yl('M 880 900 C 930 780 900 700 850 640 C 910 660 930 640 940 600 C 960 650 1000 650 1080 610 C 1030 680 1010 780 1070 900 Z'), by('#33222A'))
    r = np.random.default_rng(14)
    for i in range(90):
        a, b, q = r.random(3)
        x = 960 + 430 * (a - .5) * 2 * math.sqrt(max(.05, 1 - (b - .5) ** 2 * 3.2))
        y = 330 + 330 * b
        c.drawCircle(x + 5 * math.sin(u + i), y, 30 + 46 * q, by(kar_renk('#3E5A48', '#8FA870', q * .7), .72))
    isik(c, 960, 560, 620, '#FFE3A0', .5)
    for i, (xx, q, b, s) in enumerate(((800, '#4F8A86', 'acik', .72), (720, '#C07A3E', 'acik', .62))):
        with kon(c, xx, 905):
            insan(c, kar_renk(q, '#33222A', .4), b, s=s)
    vinyet(c, .5)


def ck_yikik(c, u, dd):
    """olabilecek olan: yıkılmış duvar, açığa çıkan sandık, yaklaşan yabancılar"""
    yak(c, u, dd, 1.0, 1.1, y=H * .60)
    gok(c, FIRTINA, [0, .4, .7])
    bulutlar(c, u, '#3C4756', .95, 7, 20, 330, tohum=5, hiz=22)
    for i in (0, 1, 5, 6, 7):
        xx, y, w, h, r, kb, th = SEHIR[i]
        with kon(c, xx + (-60 if i < 2 else 60), y + 50, .92):
            ev(c, w, h, r, 1, .2, bool(kb), th, .55)
    c.drawRect(skia.Rect(-60, 770, W + 60, H + 80), by('#000', 1, shader=dg(0, 770, 0, H, ['#5B5360', '#1E1A28'])))
    r = np.random.default_rng(6)
    for i in range(46):
        a, b, q = r.random(3)
        x, y = 930 + (a - .5) * 1050, 935 - 90 * b * (1 - abs(a - .5) * 1.7)
        with kon(c, x, y, 1, 80 * (q - .5)):
            c.drawRoundRect(skia.Rect(-38, -20, 38, 20), 6, 6, by('#000', 1, shader=dg(0, -20, 0, 20, ['#A08070', '#4A3A3C'])))
    with kon(c, 930, 900, 1.05):
        sandik(c, cl((u - .4) / .8), 1, u)
    p = cl(u / max(1, dd))
    for i, (x0, x1, q, b) in enumerate(((120, 560, '#3A3346', 'sarik'), (-40, 440, '#2F3A4A', 'sarik'), (1840, 1330, '#3A3346', 'ortu'), (1990, 1450, '#2F3A4A', 'sarik'))):
        with kon(c, lp(x0, x1, yum(p)), 1010 + 14 * (i % 2)):
            insan(c, q, b, basrenk='#6D6A78', s=1.35, kol=.45 * yum(cl(p * 1.6 - .5)), yon=1 if i < 2 else -1, ten='#5B4A48')
    vinyet(c, .8)


def ck_buyume(c, u, dd):
    """mevsimler geçer, çocuklar büyür"""
    p = cl(u / max(1, dd * .92))
    fz = (u * .62) % 1
    g = .5 + .5 * math.cos(fz * 6.28)
    yak(c, u, dd, 1.0, 1.06, y=H * .6)
    gok(c, gun_dongu(g, GUNDUZ), [0, .4, .72])
    yildizlar(c, u, 1 - g)
    gunes(c, 960 + 1000 * math.sin(fz * 6.28), 760 - 600 * math.cos(fz * 6.28), 54)
    ay(c, 960 - 1000 * math.sin(fz * 6.28), 760 + 600 * math.cos(fz * 6.28), 42)
    zm = kar_renk('#2B2540', '#C4905F', g)
    c.drawRect(skia.Rect(-60, 770, W + 60, H + 80), by('#000', 1, shader=dg(0, 770, 0, H, [zm, kar_renk(zm, '#120A12', .55)])))
    with kon(c, 1060, 930, 1.45):
        with katman(c, 1):
            duvar(c, 0, 0, renk=kar_renk('#5A4A5C', '#B98658', g))
    with kon(c, 330, 940, 1.1 + 1.5 * p):
        filiz(c, .25 + .75 * p, u)
    for i, (xx, q, s0, s1) in enumerate(((560, '#4F8A86', .62, 1.5), (690, '#C07A3E', .52, 1.42))):
        with kon(c, xx, 1000):
            insan(c, kar_renk(kar_renk(q, '#1A1630', .5), q, g), 'acik' if p < .72 else 'sarik', s=lp(s0, s1, p))
    vinyet(c, .5)


def ck_sandik_acilis(c, u, dd):
    yak(c, u, dd, 1.0, 1.12, y=H * .6)
    gok(c, SAFAK, [0, .4, .75])
    gunes(c, 960, 430, 60)
    c.drawRect(skia.Rect(-60, 760, W + 60, H + 80), by('#000', 1, shader=dg(0, 760, 0, H, ['#B98050', '#4A2C20'])))
    with kon(c, 960, 960, 2.0):
        sandik(c, yum(cl((u - .3) / 1.0)), 1, u)
    for x, q, y_ in ((560, '#4F8A86', 1), (1370, '#C07A3E', -1)):
        with kon(c, x, 1000):
            insan(c, q, 'sarik', s=1.9, kol=.35, yon=y_)
    vinyet(c, .5)


def ck_ev(golge=None, pal=GECE, isikl=1.0, fidan=None, cift=True):
    """anne babanın evi: penceredeki lamba, içeride iki siluet"""
    def f(c, u, dd):
        yak(c, u, dd, 1.0, 1.10, x=W * .5, y=H * .56)
        gok(c, pal, [0, .42, .75])
        if pal is GECE:
            yildizlar(c, u, 1, 220)
            ay(c, 1560, 200)
        else:
            gunes(c, 1500, 480, 66)
            bulutlar(c, u, '#FFE9D0', .5, 5, 60, 320, tohum=8)
        kumul(c, 740, 120, kar_renk('#7A5A48', pal[1], .4), kar_renk('#3A2A38', pal[1], .3), 15)
        g = .55 if pal is GECE else .05
        c.drawRect(skia.Rect(-60, 830, W + 60, H + 80), by('#000', 1, shader=dg(0, 830, 0, H, [kar_renk('#A9744C', pal[1], .4 * (g > .1)), kar_renk('#4A2C28', '#0E0B1C', g)])))
        with kon(c, 960, 880, 2.5):
            ev(c, 360, 230, '#B98A62', 1, 0, False, 2, g)
        rr = skia.Rect(700, 440, 960, 640)  # büyük pencere
        c.drawRoundRect(rr, 20, 20, by(kar_renk('#1C1220', '#FFC870', isikl)))
        c.save()
        c.clipRect(rr)
        isik(c, 830, 470, 240, '#FFF0B8', .8 * isikl)
        for x, q, b in ((770, '#4A2A20', 'sarik'), (880, '#5A3226', 'ortu')) if cift else ():
            with kon(c, x, 700):
                insan(c, q, b, basrenk='#6B3E2A', s=1.02, ten='#4A2A20')
        c.restore()
        c.drawRoundRect(rr, 20, 20, cz('#3A2430', 14))
        c.drawLine(830, 440, 830, 640, cz('#3A2430', 8))
        isik(c, 830, 540, 520, '#FFB552', .5 * isikl)
        if fidan is not None and u > fidan:
            with kon(c, 1420, 940, 1.6):
                isik(c, 0, -110, 260, '#FFF0B8', .45)
                filiz(c, yum(cl((u - fidan) / 3.0)), u)
        if golge is not None and u > golge:
            p = yum(cl((u - golge) / 2.4))
            c.drawRect(skia.Rect(-200, -200, W + 200, H + 200), by('#000', .82 * p, shader=dg(W * 1.1, 0, W * (.25 + .2 * (1 - p)), H, [('#05060F', 1), ('#05060F', .75), ('#05060F', 0)], [0, .55, 1])))
            b = (u * .55) % 1
            if .5 < b < .56:
                c.drawRect(skia.Rect(-200, -200, W + 200, H + 200), by('#BFD2FF', .30))
        vinyet(c, .65)
    return f


def ck_filo(delikli=False, zincir=True, z=(1.0, 1.08)):
    """kralın filosu"""
    def f(c, u, dd):
        yak(c, u, dd, *z, y=H * .56)
        gok(c, ['#1A0F1C', '#5A2430', '#C2613A'], [0, .42, .68])
        bulutlar(c, u, '#3A1C2A', .9, 7, 20, 360, tohum=5, hiz=14)
        gunes(c, 1420, 620, 64, '#FFB070', '#FF6A3A')
        deniz(c, u, 660, ust='#6A3440', alt='#1A1424', kat=5, y1=780, parla=(1420, '#FFB98A', .6))
        for x, y, s in ((330, 700, .40), (1560, 706, .44), (640, 716, .52), (1230, 726, .60)):
            with kon(c, x + u * 9, y + 5 * math.sin(u + x), s, .8 * math.sin(u * .7 + x)):
                gemi(c, u + x, yelken='#7A1F2A', govde='#2E1C1C', serit='#C8963F', tac=True, bayrak='#E3B34C')
        if zincir:
            with kon(c, 180 + u * 9, 770, .42, -3):
                gemi(c, u, yelken_ac=0, govde='#7B4B2A')
            c.drawPath(egri([(400 + u * 9, 742), (450 + u * 9, 770), (520 + u * 9, 742)]), cz('#B9B0A8', 5, .8))
        deniz(c, u + 2, 770, ust='#4A2836', alt='#120E1C', kat=6, gen_=1.2, parla=(1420, '#FFB98A', .5))
        if delikli:
            with kon(c, 560 - u * 12, 960 + 8 * math.sin(u * 1.1), .95, 1.6 * math.sin(u * .8)):
                gemi(c, u, delik=1, insanlar=BALIKCI, su=1, yelken='#D9C7A0')
            deniz(c, u + 5, 985, ust='#2E1C2A', alt='#0E0A16', kat=3, gen_=1.3)
        vinyet(c, .6)
    return f


def ck_liman(c, u, dd):
    """yoksul denizciler ve gemileri"""
    yak(c, u, dd, 1.0, 1.09, y=H * .57)
    gok(c, SAFAK, [0, .4, .68])
    gunes(c, 420, 560, 56)
    bulutlar(c, u, '#FFE2CC', .5, 5, 60, 360, tohum=2)
    daglar(c, 676, 110, '#7D6E93', tohum=13)
    deniz(c, u, 670, ust='#8FA0B4', alt='#2A4A66', kat=6, parla=(420, '#FFF0CC', .8), gen_=.8)
    with kon(c, 1180, 800 + 5 * math.sin(u), .92, .8 * math.sin(u * .8)):
        gemi(c, u, insanlar=halk((-240, '#6E4A5E', 'sarik'), (250, '#8A5A2B', 'sarik')), yelken='#D9C7A0', su=1, yelken_ac=.55)
    deniz(c, u + 3, 830, ust='#5F7F98', alt='#24435E', kat=4, gen_=.8)
    c.drawRect(skia.Rect(-60, 930, 900, 962), by('#6B4428'))
    for x in range(20, 900, 120):
        c.drawRect(skia.Rect(x, 930, x + 26, H + 60), by('#4A2C1A'))
    for i in range(7):
        c.drawLine(-60, 936 + i * 4, 900, 936 + i * 4, cz('#8A5B38', 1.5, .5))
    for x, r, b, o in ((330, '#2F6B6B', 'acik', True), (560, '#6E4A5E', 'ortu', True), (760, '#8A5A2B', 'sarik', False)):
        with kon(c, x, 932):
            insan(c, r, b, s=1.05, oturan=o)
    for i in range(9):  # ağ
        c.drawPath(egri([(380 + i * 16, 890 + 3 * i), (440 + i * 9, 930), (520 + i * 4, 900 + 2 * i)]), cz('#E8DCC0', 2.5, .7))
    vinyet(c, .45)


def ck_serce(kon_an=1.2, dal=None):
    """serçe gemi kenarına konar, gagasını suya daldırır"""
    def f(c, u, dd):
        yak(c, u, dd, 1.0, 1.10, x=W * .54, y=H * .56)
        gok(c, GUNDUZ, [0, .4, .7])
        bulutlar(c, u, '#FFFFFF', .7, 5, 40, 360, tohum=6)
        deniz(c, u, 640, ust='#5FAFC0', alt='#13475F', gen_=.8, parla=(1400, '#FFFFFF', .5))
        g = yl('M -100 560 C 300 590 700 660 1010 800 L 1000 900 C 640 760 260 700 -100 690 Z')
        c.drawPath(yl('M -100 600 C 300 640 700 700 1010 830 L 900 1300 L -100 1300 Z'), by('#000', 1, shader=dg(0, 600, 0, H, ['#8A5834', '#3E2314'])))
        for j in range(5):
            c.drawPath(egri([(-100, 740 + j * 80), (400, 780 + j * 80), (960, 930 + j * 70)]), cz('#2B170C', 6, .7))
        c.drawPath(g, by('#000', 1, shader=dg(0, 560, 0, 880, ['#C68E58', '#6E4224'])))
        q = cl(u / kon_an)
        x, y = lp(1900, 975, cik(q, 2)), lp(160, 742, yum(q)) - 60 * math.sin(math.pi * q)
        eg = 0
        if dal is not None and u > dal:
            v = u - dal
            eg = 62 * (yum(v / .35) if v < .9 else 1 - yum((v - .9) / .4)) if v < 1.4 else 0
            for i in range(4):
                w = (v - .3) * .42 - i * .14
                if 0 < w < 1:
                    c.drawOval(skia.Rect(1130 - 260 * w, 905 - 56 * w, 1130 + 260 * w, 905 + 56 * w), cz('#FFFFFF', 7 * (1 - w), .85 * (1 - w)))
        with kon(c, x, y, 1.9, 0, None):
            c.scale(-1 if q < 1 else 1, 1)
            serce(c, u, 1 - q if q > .9 else 1.0 if q < 1 else 0, eg)
        vinyet(c, .4)
    return f


def ck_damla(c, u, dd):
    """bir damladan uçsuz bucaksız denize"""
    p = yum(cl((u - .8) / max(2.5, dd * .6)))
    z = lp(1.35, 1.0, p)
    c.save()
    c.translate(W / 2, H * .6)
    c.scale(z, z)
    c.translate(-W / 2, -H * .6)
    gok(c, GECE, [0, .4, .62])
    yildizlar(c, u, .3 + .7 * p, 320, 640)
    isik(c, 960, 640, 900, '#6E8CFF', .25 * p)
    deniz(c, u, 640, ust='#2C4A8A', alt='#070F2A', gen_=.7, parla=(960, '#CFE0FF', .9))
    c.restore()
    a = 1 - cl((u - 1.0) / 1.6)
    if a > 0:
        q = (u * .9)
        y = 300 + 250 * min(1, q) ** 2
        s = lp(2.4, .3, p)
        with katman(c, a):
            with kon(c, 960, y, s):
                c.drawPath(yl('M 0 -70 C 18 -30 40 -8 40 18 C 40 42 22 58 0 58 C -22 58 -40 42 -40 18 C -40 -8 -18 -30 0 -70 Z'), by('#000', 1, shader=rg(-10, 0, 80, ['#FFFFFF', '#8FD3F0', '#2F78B8'])))
                c.drawCircle(-14, 14, 8, by('#FFFFFF', .9))
    vinyet(c, .55)


def ck_kitap(yazi=None, alt=None, cok=False):
    def f(c, u, dd):
        yak(c, u, dd, 1.0, 1.10, y=H * .58)
        gok(c, ['#0B1026', '#1B1B3A', '#3A2432'])
        r = np.random.default_rng(2)
        for i in range(40):
            a, b, q = r.random(3)
            c.drawCircle(a * W, (b * H - u * (8 + 14 * q)) % H, 1.5 + 2.5 * q, by('#FFE0A0', .10 + .30 * q))
        if cok:
            for x, y, s, q in ((420, 640, .72, -7), (1500, 650, .72, 7)):
                with kon(c, x, y, s, q):
                    kitap(c, u, .5)
        with kon(c, 960, 740 if yazi else 640, 1.12 if not cok else .95):
            kitap(c, u)
        if yazi:
            harf_isik(c, yazi, W / 2, 300, 'siyah', 92, '#FFF1D2', 1, (u - .25) / .7)
        if alt:
            harf_isik(c, alt, W / 2, 376, 'sans', 40, ALTIN, 1, (u - .6) / .7)
        vinyet(c, .6)
    return f


def ck_yol_ayrimi(pal=GECE, gun=(960, 260)):
    """ikiye ayrılan yol"""
    def f(c, u, dd):
        yak(c, u, dd, 1.0, 1.08, y=H * .6)
        gok(c, pal, [0, .42, .66])
        gc = pal is GECE
        if gc:
            yildizlar(c, u, 1, 260)
            ay(c, *gun)
        else:
            gunes(c, *gun, 60)
            bulutlar(c, u, '#FFE9D0', .5, 5, 60, 330, tohum=3)
        k = (lambda r: kar_renk(r, '#1E2A66', .52)) if gc else (lambda r: r)
        daglar(c, 660, 130, k('#A8765A'), tohum=17)
        c.drawRect(skia.Rect(-80, 650, W + 80, H + 80), by('#000', 1, shader=dg(0, 650, 0, H, [k('#D9A468'), k('#8A5636')])))
        y_ = k('#F2D6A2')
        c.drawPath(yl('M 760 1160 C 820 960 800 860 560 760 C 420 706 330 682 250 664 L 300 660 C 420 672 560 700 700 750 C 850 800 930 850 958 930 C 990 850 1070 800 1220 750 C 1360 700 1500 672 1620 660 L 1670 664 C 1590 682 1500 706 1360 760 C 1120 860 1100 960 1160 1160 Z'), by(y_, .92))
        for s in (-1, 1):
            for i in range(9):
                q = i / 8
                bel = cl(u * 2.4 - i)
                x = 960 + s * lp(60, 560, q ** 1.4)
                y = lp(980, 690, q ** .7)
                with kon(c, x + (14 if i % 2 else -14) * (1 - q * .7), y, lp(1.0, .28, q ** .7), s * lp(14, 66, q)):
                    c.scale(1, .62)
                    ayak_izi(c, i % 2 == 0, k('#7A4A2C'), .8 * bel)
        vinyet(c, .55)
    return f


# ------------------------------------------------------------------ kartlar
def kart(c, tur, u, p=1.0, no=None, ters=0.0, sir=0.0):
    """320x440 kart, merkez (0,0). ters: 0 ön, 1 arka (soru işareti). sir: ışıkla açılan ikinci yüz"""
    a = abs(math.cos(ters * math.pi)) if 0 < ters < 1 else 1
    c.save()
    c.scale(max(.02, a), 1)
    arka = ters > .5
    r = skia.Rect(-170, -230, 170, 230)
    c.drawRoundRect(skia.Rect(-164, -214, 184, 250), 30, 30, by('#03040A', .55 * p, bulan=20))
    if sir:
        isik(c, 0, 0, 520, '#FFE08A', .55 * sir)
    c.save()
    c.clipRRect(skia.RRect.MakeRectXY(r, 30, 30), True)
    if arka:
        c.drawRect(r, by('#000', 1, shader=dg(0, -230, 0, 230, ['#2A3566', '#141A38'])))
        for x in range(-2, 3):
            for y in range(-3, 4):
                with kon(c, x * 86, y * 86):
                    yildiz8(c, 30, '#6E7CB8', .22, 2)
        yaz(c, '?', 0, 74, 'siyah', 220, ALTIN, 1, golge=1)
    else:
        c.save()
        c.translate(-170, -230)
        c.scale(460 / H, 460 / H)
        c.translate(-560, 0)
        KART[tur](c, u, sir)
        c.restore()
    c.restore()
    c.drawRoundRect(r, 30, 30, cz(ALTIN, 6, p))
    if no and not arka:
        c.drawCircle(-124, -184, 34, by('#0B1026', .85))
        yaz(c, str(no), -124, -169, 'siyah', 44, ALTIN)
    c.restore()


def _k_gemi(c, u, sir):
    gok(c, [kar_renk(a, b, sir) for a, b in zip(AKSAM, SAFAK)], [0, .42, .7])
    gunes(c, 1200, 420, 60)
    deniz(c, u, 640, ust='#7A6A86', alt='#13203C', kat=4)
    with kon(c, 950, 800 + 6 * math.sin(u), .82, 1.5 * math.sin(u * .8)):
        gemi(c, u, delik=1 - sir, yama=sir, insanlar=YUK)
    deniz(c, u + 2, 850, ust='#54506E', alt='#13203C', kat=4)


def _k_topac(c, u, sir):
    gok(c, [kar_renk(a, b, sir) for a, b in zip(['#141430', '#4A2F50', '#A8584A'], SAFAK)], [0, .4, .8])
    c.drawRect(skia.Rect(-60, 740, W + 60, H), by('#000', 1, shader=dg(0, 740, 0, H, ['#8A5A48', '#2A1622'])))
    if sir > .5:
        with kon(c, 960, 960, 2.4):
            isik(c, 0, -110, 260, '#FFF0B8', .5)
            filiz(c, .8, u)
    else:
        c.drawOval(skia.Rect(860, 900, 1160, 960), by('#120A12', .5, bulan=14))
        with kon(c, 920, 930, 2.0):
            topac(c, 0, 72)


def _k_duvar(c, u, sir):
    gok(c, [kar_renk(a, b, sir) for a, b in zip(AKSAM, SAFAK)], [0, .4, .75])
    c.drawRect(skia.Rect(-60, 760, W + 60, H), by('#000', 1, shader=dg(0, 760, 0, H, ['#B98050', '#3A2226'])))
    if sir > .5:
        with kon(c, 960, 780, 1.25):
            duvar(c, 0, 0)
        with kon(c, 960, 1010, 1.25):
            sandik(c, 0, 1, u)
    else:
        with kon(c, 920, 900, 1.35):
            duvar(c, 13, 1)


KART = dict(gemi=_k_gemi, topac=_k_topac, duvar=_k_duvar)


def zemin_kart(c, u):
    gok(c, ['#0B1026', '#171C40', '#2B2348'])
    for i in range(-1, 9):
        for j in range(-1, 6):
            with kon(c, i * 250 + (j % 2) * 125 - 30, j * 216 + 20 + 10 * math.sin(u * .3)):
                yildiz8(c, 92, '#5A66A8', .11, 2.5)
    isik(c, W / 2, H * .42, 1100, '#5A6CC8', .28)


def ck_kartlar(gel=(0, .45, .9), ters=None, sir=None, baslik=None, bas_an=0, vurgu=None, y=440, s=1.12):
    def f(c, u, dd):
        zemin_kart(c, u)
        yak(c, u, dd, 1.0, 1.05, y=H * .45)
        for i, tur in enumerate(('gemi', 'topac', 'duvar')):
            q = cik((u - gel[i]) / .6)
            if q <= 0:
                continue
            tr = 0 if ters is None else yum(cl((u - ters[i]) / .7)) if ters[i] is not None else 0
            if sir is not None:
                tr = 1 - yum(cl((u - sir[i]) / .8))
            sr = 0 if sir is None or tr > .5 else 1
            b = 1 + (.10 if vurgu and tur in vurgu else 0)
            with kon(c, W / 2 + (i - 1) * 470, y + 90 * (1 - q) + 8 * math.sin(u * 1.2 + i), s * b, 1.4 * math.sin(u * .8 + i * 2)):
                with katman(c, cl(q * 1.4) * (1 if not vurgu or tur in vurgu else .35)):
                    kart(c, tur, u, 1, i + 1, tr, sr)
        if baslik:
            harf_isik(c, baslik, W / 2, 800, 'siyah', 86, '#FFF1D2', 1, (u - bas_an) / .6)
        vinyet(c, .5)
    return f


def ck_ad(c, u, dd):
    """HIZIR: yeşeren ad"""
    yak(c, u, dd, 1.0, 1.07)
    gok(c, ['#08201C', '#12382E', '#2A5A40'])
    isik(c, W / 2, 470, 900, '#8BE0A6', .35)
    with kon(c, W / 2, 470, 1, u * 5):
        yildiz8(c, 330 * cik(u / 1.2), '#8BE0A6', .55, 4)
        yildiz8(c, 392 * cik(u / 1.5), '#8BE0A6', .25, 2)
    for i in range(12):
        x = 120 + i * 154
        with kon(c, x, H + 10, 1.3):
            filiz(c, cl(u / 1.8 - (i * 7 % 5) * .08), u + i, '#4FA060')
    harf_isik(c, 'HIZIR', W / 2, 540, 'siyah', 210, '#F1FFE9', 1, u / .7, aralik=16)
    vinyet(c, .6)


def ck_sart(c, u, dd):
    zemin_kart(c, u)
    yak(c, u, dd, 1.0, 1.08, y=H * .42)
    harf_isik(c, 'TEK ŞART', W / 2, 330, 'sansb', 46, YESIL, 1, (u - .1) / .5, aralik=12)
    harf_isik(c, 'HİÇBİR ŞEY SORMA', W / 2, 500, 'siyah', 138, '#FFF1D2', 1, (u - .9) / .7)
    p = cl((u - 1.6) / .8)
    if p > 0:
        haklar(c, 3, p, 9, 640)
    vinyet(c, .6)


def ck_baslik(c, u, dd):
    gok(c, GECE, [0, .45, .8])
    yildizlar(c, u, 1, 300, 900)
    yak(c, u, dd, 1.0, 1.07, y=H * .45)
    isik(c, W / 2, 440, 1000, '#5A6CC8', .4)
    with kon(c, W / 2, 440, 1, u * 3):
        yildiz8(c, 410 * cik(u / 1.4), ALTIN, .40, 3)
        yildiz8(c, 470 * cik(u / 1.8), ALTIN, .18, 2)
    deniz(c, u, 860, ust='#22356A', alt='#070D22', gen_=.6, parla=(960, '#FFE9B8', .6), kat=5)
    harf_isik(c, 'HZ. MUSA ile HIZIR', W / 2, 460, 'siyah', 150, '#FFF1D2', 1, (u - .15) / .8)
    harf_isik(c, 'Üç olay, üç sır', W / 2, 560, 'egik', 72, ALTIN, 1, (u - .6) / .8)
    harf_isik(c, 'KEHF SURESİ, 60–82', W / 2, 650, 'sansb', 34, '#C9D3F5', .9, (u - 1.0) / .8, aralik=8)
    vinyet(c, .5)


def ck_halk(c, u, dd):
    """dinleyen halk; karşıda dağ, tepede asa"""
    yak(c, u, dd, 1.0, 1.09, x=W * .5, y=H * .55)
    gok(c, AKSAM, [0, .42, .7])
    yildizlar(c, u, .5)
    daglar(c, 700, 420, '#5A3F5E', '#7A4F60', tohum=21, puruz=.52)
    kumul(c, 800, 100, '#A86F55', '#5A3844', 6)
    with kon(c, 960, 742, .62):
        isik(c, 0, -230, 560, '#FFD98A', .7)
        asa(c)
    r = np.random.default_rng(10)
    renkler = ['#6E4A5E', '#2F6B6B', '#8A5A2B', '#5B4B7A', '#7A3E3A', '#46663F']
    for j in range(4):
        for i in range(11 - j):
            x = 110 + i * (172 + 18 * j) + 60 * (j % 2) + 20 * r.random()
            q = renkler[int(r.integers(0, 6))]
            with kon(c, x, 842 + j * 78):
                insan(c, kar_renk(q, '#241830', .45 - .07 * j), ['sarik', 'ortu', 'sarik'][int(r.integers(0, 3))], basrenk=kar_renk('#E8D9BE', '#5A3F5E', .3), s=.82 + .2 * j, oturan=True)
    vinyet(c, .6)


def ck_yildiz_gok(c, u, dd):
    """uçsuz bucaksız gök, altta küçücük bir dünya"""
    kamera(c, W / 2, H * .5 - 120 * yum(cl(u / dd)), 1.0)
    c.drawRect(skia.Rect(-100, -400, W + 100, H + 100), by('#000', 1, shader=dg(0, -300, 0, H, ['#02040E', '#0B1434', '#2A3670'])))
    for k in range(3):
        c.save()
        c.translate(0, -260 + k * 60)
        yildizlar(c, u, 1, 240, 1100, 30 + k)
        c.restore()
    c.save()
    c.translate(W / 2, 330)
    c.rotate(-24)
    isik(c, 0, 0, 1150, '#8FA4FF', .35, ry=150)
    isik(c, 0, 0, 700, '#FFE6C8', .28, ry=70)
    c.restore()
    daglar(c, 1010, 90, '#0A0F26', tohum=23)
    vinyet(c, .4)


def ck_sepet(c, u, dd):
    yak(c, u, dd, 1.0, 1.12, y=H * .55)
    gok(c, ['#1A1430', '#3A2438', '#5A3630'])
    c.drawRect(skia.Rect(-60, 800, W + 60, H + 80), by('#000', 1, shader=dg(0, 800, 0, H, ['#6B4634', '#24141A'])))
    isik(c, 960, 520, 900, '#FFB865', .45)
    with kon(c, 960, 620, 1.45):
        c.drawOval(skia.Rect(-210, 196, 210, 240), by('#0C060A', .55, bulan=12))
        sepet(c, False)
        with kon(c, 20, -8 + 4 * math.sin(u * 2), 1.15, -30 + 2 * math.sin(u * 2.4)):
            balik(c, u, hiz=2.5)
        sepet(c)
    vinyet(c, .7)


def ck_ruyaci_harita(c, u, dd, sam):
    """Türkiye → Samandağ"""
    x0, y0 = izdus(38.9, 35.2)
    x1, y1 = izdus(36.12, 35.98)
    p = yum(cl((u - .1) / max(.8, sam)))
    s = math.exp(lp(math.log(.105), math.log(.62), p))
    q = (math.log(s) - math.log(.105)) / (math.log(.62) - math.log(.105))
    harita(c, lp(x0, x1, q ** .55), lp(y0, y1, q ** .55), s, guc=cl(.35 + p))
    if u > sam:
        v = u - sam
        b = cik(v / .35)
        c.save()
        c.translate(W / 2, H / 2)
        for i in range(2):
            w = (v * .5 + i / 2) % 1
            c.drawCircle(0, 0, 20 + 120 * w, cz('#FFF1C2', 5 * (1 - w), 1 - w))
        c.translate(0, -160 * (1 - b))
        c.drawPath(yl('M 0 0 C -14 -34 -46 -60 -46 -96 C -46 -124 -24 -142 0 -142 C 24 -142 46 -124 46 -96 C 46 -60 14 -34 0 0 Z'), by('#C8392F'))
        c.drawCircle(0, -97, 18, by('#FFFFFF'))
        c.restore()
        harf_isik(c, 'SAMANDAĞ', W / 2 - 90, H / 2 - 60, 'siyah', 84, '#FFF1D2', 1, (v - .15) / .5, hiza='sag')
        harf_isik(c, 'Hatay', W / 2 - 94, H / 2 - 4, 'sans', 42, ALTIN, 1, (v - .3) / .5, hiza='sag')
    vinyet(c, .45)


def ck_nehir_agzi(c, u, dd):
    """kuş bakışı: nehrin denize kavuşması"""
    yak(c, u, dd, 1.18, 1.0)
    c.drawRect(skia.Rect(-100, -100, W + 100, H + 100), by('#000', 1, shader=dg(0, 0, W * .6, 0, ['#0F4B78', '#1E86A0'])))
    kiyi = [(900 + 60 * math.sin(y * .006) + 22 * math.sin(y * .019), y) for y in range(-140, H + 200, 60)]
    p = egri(kiyi)
    p.lineTo(W + 200, H + 200)
    p.lineTo(W + 200, -140)
    p.close()
    c.drawPath(p, by('#000', 1, shader=dg(900, 0, W, H, ['#E3C88E', '#8FA45E', '#5E8350'], [0, .22, 1])))
    r = np.random.default_rng(5)
    for i in range(60):
        a, b, q = r.random(3)
        x, y = 1090 + 860 * a, b * H * 1.1 - 40
        if abs(y - 560 - 90 * math.sin((x - 900) * .006)) > 120:
            c.drawCircle(x, y, 16 + 30 * q, by(kar_renk('#3E6B3C', '#A8B868', q), .45))
    nh = egri([(x, 560 + 90 * math.sin((x - 900) * .006)) for x in range(860, W + 240, 60)])
    c.drawPath(nh, cz('#EAD9A8', 122, .7))
    c.drawPath(nh, cz('#3FA3A8', 96))
    c.drawPath(nh, cz('#8FDCD8', 20, .35, bulan=6))
    for k in range(3):
        c.drawPath(egri([(860 - 60 - k * 90, 560 - 120 - k * 50), (760 - k * 120, 560 + 8 * math.sin(u + k)), (860 - 60 - k * 90, 560 + 120 + k * 50)]), cz('#BFF3EE', 26, .20 - .05 * k, bulan=14))
    for j, (al, kal, b) in enumerate(((.25, 40, 10), (.8, 9, 1))):
        c.drawPath(egri([(x - 14 - 10 * math.sin(u * 1.2 + y * .02 + j), y) for x, y in kiyi]), cz('#F6FFFC', kal, al, bulan=b))
    vinyet(c, .5)


def ck_pencere(c, u, dd):
    """yağmurlu gece, mum, beklenen haber"""
    yak(c, u, dd, 1.0, 1.09, x=W * .5, y=H * .5)
    c.drawRect(skia.Rect(-60, -60, W + 60, H + 60), by('#1A1220'))
    c.drawRect(skia.Rect(-60, 850, W + 60, H + 60), by('#000', 1, shader=dg(0, 850, 0, H, ['#5A3626', '#24120E'])))
    r_ = skia.Rect(560, 130, 1360, 760)
    c.save()
    c.clipRect(r_)
    c.drawRect(r_, by('#000', 1, shader=dg(0, 130, 0, 760, ['#0A1230', '#24345E'])))
    r = np.random.default_rng(4)
    for i in range(90):
        a, b, q = r.random(3)
        y = (b * 900 + u * (620 + 380 * q)) % 900 + 30
        x = 540 + a * 860 - y * .12
        c.drawLine(x, y, x - 7, y + 46, cz('#A9C4FF', 2.2, .35 + .3 * q))
    c.restore()
    c.drawRect(r_, cz('#6B4430', 34))
    c.drawLine(960, 130, 960, 760, cz('#6B4430', 20))
    c.drawLine(560, 440, 1360, 440, cz('#6B4430', 20))
    fl = 1 + .10 * math.sin(u * 11) * math.sin(u * 7.3)
    isik(c, 1240, 760, 620, '#FFB552', .62 * fl)
    c.drawRect(skia.Rect(1214, 800, 1266, 940), by('#000', 1, shader=dg(1214, 0, 1266, 0, ['#C9B890', '#FFF6DC', '#B9A070'])))
    with kon(c, 1240, 796, 1, 4 * math.sin(u * 5)):
        c.drawPath(yl('M 0 0 C -20 -16 -16 -44 0 -76 C 16 -44 20 -16 0 0 Z'), by('#FFD98A'))
        c.drawPath(yl('M 0 -2 C -9 -12 -8 -26 0 -44 C 8 -26 9 -12 0 -2 Z'), by('#FFFFFF'))
    c.drawPath(yl('M 640 900 L 960 880 L 1010 1000 L 670 1024 Z'), by('#F0E3C4'))
    c.drawPath(yl('M 640 900 L 820 966 L 960 880'), cz('#B99A66', 5, .8))
    vinyet(c, .7)


def ck_kucuk_kayik(c, u, dd):
    yak(c, u, dd, 1.0, 1.08, y=H * .56)
    gok(c, FIRTINA, [0, .42, .7])
    bulutlar(c, u, '#39434F', .95, 8, 0, 380, tohum=5, hiz=30, olcek=1.2)
    b = (u * .4 + .2) % 1
    if .60 < b < .64 or .67 < b < .69:
        c.drawRect(skia.Rect(-60, -60, W + 60, H + 60), by('#DCE8FF', .35))
    deniz(c, u * 1.5, 640, ust='#4C5E6C', alt='#0E1822', gen_=2.0, kat=6, y1=860)
    with kon(c, 960, 800 + 30 * math.sin(u * 1.5), .42, 9 * math.sin(u * 1.5 + 1)):
        gemi(c, u, delik=1, yelken_ac=.35, su=1)
    deniz(c, u * 1.5 + 2, 830, ust='#33434F', alt='#0A121A', gen_=2.0, kat=5)
    r = np.random.default_rng(4)
    for i in range(110):
        a, q, f_ = r.random(3)
        y = (q * 1300 + u * (900 + 500 * f_)) % 1300 - 100
        x = a * 2200 - y * .25
        c.drawLine(x, y, x - 14, y + 56, cz('#C9D8EA', 2.4, .25))
    vinyet(c, .65)


def ck_bulut_ustu(c, u, dd):
    """fırtınanın üstüne çıkınca güneş"""
    p = yum(cl(u / max(2.0, dd * .72)))
    gok(c, [kar_renk(a, b, p) for a, b in zip(FIRTINA, ['#3E7FC0', '#9CCBE6', '#FFE9C0'])], [0, .5, 1])
    gunes(c, 960, lp(700, 330, p), 84, a=p)
    if p > .3:
        for i in range(14):
            with kon(c, 960, lp(700, 330, p), 1, i * 25.7 + u * 3):
                c.drawPath(yl('M -16 -140 L 16 -140 L 60 -1300 L -60 -1300 Z'), by('#FFF3D0', .06 * p, mod=EKRAN))
    for k in range(4):
        c.save()
        c.translate(0, lp(-500 - 200 * k, 480 + 95 * k, p))
        bulutlar(c, u, kar_renk('#39434F', ['#F8EFE2', '#FFFFFF', '#F2E6DA', '#FFFFFF'][k], p), 1, 9, 40, 160, tohum=20 + k, hiz=8 + 5 * k, olcek=1.35)
        c.restore()
    c.drawRect(skia.Rect(0, lp(-200, 900, p), W, H + 200), by('#FFFFFF' if p > .5 else '#39434F', .55, bulan=60))
    vinyet(c, .3)


def ck_magara(c, u, dd):
    """sıradaki hikâye: mağara"""
    yak(c, u, dd, 1.0, 1.12, y=H * .48)
    c.drawRect(skia.Rect(-60, -60, W + 60, H + 60), by('#0B0910'))
    g = yl('M 520 900 C 470 640 560 330 780 240 C 900 180 1060 190 1180 260 C 1380 370 1460 650 1400 900 Z')
    c.save()
    c.clipPath(g, True)
    gok(c, ['#2C4A78', '#C98A9A', '#FFD9A0'], [.1, .5, .82])
    gunes(c, 960, 600, 60)
    daglar(c, 800, 150, '#6B5670', tohum=31)
    c.restore()
    isik(c, 960, 620, 900, '#FFD9A0', .45)
    for d_, r_ in (('M -60 -60 L 560 -60 L 700 230 L 470 560 L 520 940 L 300 1140 L -60 1140 Z', '#17131F'), ('M 1980 -60 L 1360 -60 L 1210 220 L 1440 520 L 1400 940 L 1640 1140 L 1980 1140 Z', '#1B1624')):
        c.drawPath(yl(d_), by(r_, .9))
    c.drawPath(yl('M -60 820 C 400 780 1500 780 1980 820 L 1980 1140 L -60 1140 Z'), by('#1F1926'))
    for i in range(7):
        x = 600 + i * 122
        c.drawPath(egri([(x - 58, 868 + (i % 2) * 34), (x - 20, 838 + (i % 2) * 34), (x + 30, 842 + (i % 2) * 34), (x + 62, 868 + (i % 2) * 34)], True), by(['#4A3A52', '#3A4A58', '#55413A'][i % 3]))
        c.drawCircle(x - 62, 858 + (i % 2) * 34, 14, by('#6B4A3A'))
    harf_isik(c, 'SIRADAKİ HİKÂYE', W / 2, 330, 'sansb', 36, '#FFFFFF', .95, (u - .3) / .6, aralik=10)
    harf_isik(c, 'Yedi Uyurlar', W / 2, 440, 'siyah', 120, '#FFF1D2', 1, (u - .6) / .6)
    vinyet(c, .7)


def ck_abone(c, u, dd):
    zemin_kart(c, u)
    q = cik(u / .5)
    with kon(c, W / 2, 250, q):
        c.drawRoundRect(skia.Rect(-250, -62, 250, 62), 62, 62, by('#D42A3C'))
        yaz(c, 'ABONE OL', 0, 20, 'sansb', 58, '#FFFFFF', 1, aralik=3)
    harf_isik(c, 'Sen olsan ilk hangisinde dayanamazdın?', W / 2, 400, 'egik', 56, '#FFF1D2', 1, (u - .3) / .6)
    harf_isik(c, '@hertelden.60snbilgi', W / 2, 1010, 'sans', 34, '#C9D3F5', .8, (u - .6) / .6)
    for x in (560, 1360):  # YouTube bitiş ekranı için boş çerçeveler
        c.drawRoundRect(skia.Rect.MakeXYWH(x - 320, 500, 640, 360), 24, 24, by('#0B1026', .75 * q))
        c.drawRoundRect(skia.Rect.MakeXYWH(x - 320, 500, 640, 360), 24, 24, cz(ALTIN, 4, .6 * q))
        with kon(c, x, 680):
            yildiz8(c, 90, ALTIN, .22 * q, 3)
    vinyet(c, .4)


# ------------------------------------------------------------------ satır satır sahneler
def s0(c, t, d, k):
    kurgu(c, t, d, k, [
        (0, ck_gemi(s=.80, z=(1.0, 1.25))),
        ('gemiyi', ck_govde(an=max(.35, k('deliyor') - k('gemiyi') + .1)), .35),
        ('Sonra', ck_topac(devril=1.9)),
        ('En sonunda', ck_sehir(1.0, .15)),
        ('yıkılan', ck_duvar(dogrul=max(.3, k('onarıyor') - k('yıkılan')))),
        ('Üç olay', ck_kartlar((0, .35, .7))),
        ('Yanındaki', ck_col(AKSAM, ('#B97A5C', '#6B4048'), izler=5, gun=(1420, 560))),
        ('O yolcu', ck_col(AKSAM, ('#B97A5C', '#6B4048'), asali=True, gun=(560, 520), tohum=5)),
        ('Ve üç', ck_kartlar((-2, -2, -2), ters=(.5, .8, 1.1))),
    ])


def s1(c, t, d, k):
    kurgu(c, t, d, k, [(0, ck_baslik), ('Bazı', ck_kitap(alt=None))])


def s2(c, t, d, k):
    kurgu(c, t, d, k, [(0, ck_halk), ('Oysa', ck_yildiz_gok, 1.2), ('İki denizin', lambda c, u, dd: iki_deniz(c, u, dd, k('kul') - k('İki denizin'))),
                       ('Musa’nın', ck_col(SAFAK, ('#D9A07A', '#8A5A5A'), asali=True, gun=(1340, 520)))])


def s3(c, t, d, k):
    kurgu(c, t, d, k, [(0, ck_sepet), ('Musa', ck_col(izler=4.2)), ('Kararlıydı', lambda c, u, dd: iki_deniz(c, u, dd)), ('Gerekirse', ck_col(hizli=.75, izler=9))])


def s4(c, t, d, k):
    kurgu(c, t, d, k, [
        (0, ck_kaya(sepetli=True, sicra=k('balık denize') + .15)),
        ('sularda', ck_balik_yolu, .5),
        ('Genç', ck_kaya(sepetli=True, balik_ic=False, z=(1.25, 1.35))),
        ('Yeniden', ck_col(izler=5)),
        ('Yemeğimizi', ck_sofra),
        ('Genç adam', ck_kaya(sepetli=True, balik_ic=False, z=(1.15, 1.3))),
        ('Musa’nın cevabı', ck_kaya(isikl=lambda u: yum(cl(u / 2.2)), z=(1.0, 1.15))),
        ('Kendi', ck_col(SAFAK, ('#D9A07A', '#8A5A5A'), izler=6, ters=True, gun=(960, 560))),
    ])


def s5(c, t, d, k):
    kurgu(c, t, d, k, [
        (0, ck_kaya(SAFAK, yosun=lambda u: cl(u / 2.6), isikl=lambda u: .5, gun=(1480, 430), su=('#8FA0B4', '#2A4A66'))),
        ('Kur’an', ck_kitap()),
        ('Hadislerdeki', ck_ad),
        ('Musa nazikçe', ck_kaya(SAFAK, yosun=lambda u: 1, isikl=lambda u: .4, gun=(1480, 430), su=('#8FA0B4', '#2A4A66'), z=(1.2, 1.3))),
        ('Cevap', ck_ufuk()),
        ('İç yüzünü', ck_dalgin_kaya),
        ('Musa söz', ck_col(SAFAK, ('#D9A07A', '#8A5A5A'), asali=True, gun=(700, 500), tohum=5)),
        ('Hızır’ın tek', ck_sart),
    ])


def s6(c, t, d, k):
    dal = k('gagasını') - k('O sırada') + .25
    kurgu(c, t, d, k, [
        (0, ck_gemi(SAFAK, gun=(520, 540), su=('#8FA0B4', '#2A4A66'), yol=-26, gx=1180)),
        ('Hadise', ck_gemi(GUNDUZ, gun=(1500, 300), su=('#6FB4C4', '#16506A'), yol=14, gx=860)),
        ('O sırada', ck_serce(max(.9, k('kondu') - k('O sırada')), dal)),
        ('Hızır dedi', ck_damla),
    ])


def s7(c, t, d, k):
    m = k('Hem')
    kurgu(c, t, d, k, [
        (0, ck_govde(an=k('söküverdi') + .1, pal=GUNDUZ, su=('#5FA3B4', '#123F55'))),
        ('Hem', ck_gemi(GUNDUZ, gun=(1500, 300), su=('#6FB4C4', '#16506A'), delik=1, z=(1.1, 1.0))),
        ('Musa dayanamadı', ck_ambar),
        ('Hızır sakindi', ck_ufuk(GUNDUZ, ('#7FBCC8', '#1C5670'), (960, 420))),
        ('Musa verdiği', ck_ufuk(AKSAM, ('#7A5A70', '#1A2444'), (960, 600))),
    ])
    a = k('Musa verdiği')
    haklar(c, 3 if t < k('Unuttum') else 2, cl((t - a) / .6), t - k('Unuttum') if t >= k('Unuttum') else 9)


def s8(c, t, d, k):
    kurgu(c, t, d, k, [
        (0, ck_col(AKSAM, ('#B97A5C', '#6B4048'), izler=5, gun=(1420, 560), cift=True)),
        ('Karşılarına', ck_topac(devril=k('hayatına') - k('Karşılarına') + .3)),
        ('Musa sarsıldı', ck_gemi(FIRTINA, gun=None, su=('#3F4C58', '#0C141C'), kisi=None, s=.001, dalga=1.8)),
        ('Cevap', ck_topac(yatik=True, pal=GECE, kararma=.35, z=(1.25, 1.35))),
        ('Musa bu kez', ck_ufuk(GECE, ('#2C4680', '#070F2A'), (1430, 300))),
    ])
    a, b = k('Musa bu kez'), k('Bundan')
    haklar(c, 2 if t < b else 1, cl((t - a) / .6), t - b if t >= b else 9)


def s9(c, t, d, k):
    kk = k('Kapılar') - k('Kimse')
    kurgu(c, t, d, k, [
        (0, ck_sehir(1.0, 1.0, halki=True)),
        ('Yiyecek', ck_kapi(9)),
        ('Kimse', ck_kapi(.8, tohum=3, renk='#B98A62'), .4),
        ('Kapılar', ck_sehir(lambda i, u: cl((u - .15 * i) / .25), lambda i, u: 1 - cl((u - .3 - .22 * i) / .3), z=(1.02, 1.12)), .4),
        ('Ve orada', ck_duvar()),
        ('Hızır durdu', ck_duvar(dogrul=max(.3, k('doğrulttu') - k('Hızır durdu') - .2), z=(1.05, 1.15))),
        ('Musa yine', ck_duvar(eg=0, z=(1.25, 1.32))),
        ('Bu üçüncüydü', ck_ufuk(GECE, ('#2C4680', '#070F2A'), (1430, 300))),
        ('İşte', ck_yol_ayrimi()),
    ])
    a, z = k('Bu üçüncüydü'), k('İşte')
    haklar(c, 0 if t > a + .5 else 1, cl((t - a) / .4) * (1 - cl((t - z) / .5)), t - a - .5 if t > a + .5 else 9)


def s10(c, t, d, k):
    kurgu(c, t, d, k, [(0, ck_kartlar((.1, .4, .7), baslik='SEN OLSAYDIN?', bas_an=k('Sen') - .1)), ('Çünkü', ck_kartlar((-2, -2, -2), ters=(-3, -3, -3)))])


def s11(c, t, d, k):
    kurgu(c, t, d, k, [
        (0, ck_liman),
        ('Ama ileride', ck_filo()),
        ('Hızır gemiyi', ck_govde(dolu=1, pal=GUNDUZ, su=('#5FA3B4', '#123F55'), z=(1.1, 1.0))),
        ('Kusurlu', ck_filo(True, False)),
        ('Yoksulların', ck_gemi(SAFAK, gun=(1420, 520), su=('#8FA0B4', '#2A4A66'), delik=1, yol=10, gx=800, kisi=BALIKCI)),
        ('Bir tahta', ck_govde(dolu=1, yama=.1, pal=SAFAK, su=('#7F93A8', '#22405A'), kisi=BALIKCI)),
    ])


def _ilke(c, u, dd, k1):
    zemin_kart(c, u)
    yak(c, u, dd, 1.0, 1.06, y=H * .42)
    p = (u - k1) / .7
    harf_isik(c, 'Hiçbir ilahi din,', W / 2, 360, 'siyah', 92, '#FFF1D2', 1, p)
    harf_isik(c, 'suçsuz bir insanın öldürülmesini', W / 2, 470, 'siyah', 92, '#FFF1D2', 1, p - .5)
    harf_isik(c, 'onaylamaz.', W / 2, 580, 'siyah', 92, ALTIN, 1, p - 1.0)
    harf_isik(c, 'Kur’an Yolu Tefsiri', W / 2, 680, 'sans', 38, '#C9D3F5', .9, (u - .2) / .6)
    vinyet(c, .6)


def s12(c, t, d, k):
    kurgu(c, t, d, k, [
        (0, ck_ev()),
        ('Çocuğun', ck_ev(golge=.5, cift=True)),
        ('Rablerinin', ck_ev(pal=SAFAK, isikl=.6, fidan=.4)),
        ('Müfessirler', ck_kitap(cok=True)),
        ('Kur’an Yolu', lambda c, u, dd: _ilke(c, u, dd, k('Hiçbir') - k('Kur’an Yolu'))),
    ])


def s13(c, t, d, k):
    kurgu(c, t, d, k, [
        (0, ck_duvar(eg=0, pal=GUNDUZ, gece=0, cocuklar=1)),
        ('Altında', ck_yeralti),
        ('Babaları', ck_agac),
        ('Duvar yıkılsaydı', ck_yikik),
        ('Oysa', ck_buyume),
        ('hazinelerini', ck_sandik_acilis),
        ('Kapılarını', ck_sehir(1.0, lambda i, u: 1.0 if i == 2 else 0.0, pal=GECE, gece=.6, x=900, z=(1.0, 1.25), x1=660)),
        ('Hızır son', ck_kaya(SAFAK, yosun=lambda u: 1, isikl=lambda u: .5, gun=(1480, 430), su=('#8FA0B4', '#2A4A66'))),
    ])


def s14(c, t, d, k):
    kurgu(c, t, d, k, [
        (0, ck_kartlar((-2, -2, -2), sir=(.3, .8, 1.3))),
        ('Gemi gerçekten', ck_govde(dolu=1, z=(1.0, 1.06))),
        ('Ama gördüğü', ck_filo(True, False, z=(1.25, 1.0))),
        ('Bizim', ck_kucuk_kayik),
        ('Bir kapı', ck_kapi(.7, tohum=5)),
        ('Beklediğimiz', ck_pencere),
        ('Kıssa', ck_kitap()),
        ('Yalnızca', ck_bulut_ustu, 1.0),
    ])


def s15(c, t, d, k):
    kurgu(c, t, d, k, [
        (0, lambda c, u, dd: iki_deniz(c, u, dd)),
        ('Ama', lambda c, u, dd: ck_ruyaci_harita(c, u, dd, k('Samandağ') - k('Ama') + .2)),
        ('Asi', ck_nehir_agzi),
        ('Yöredeki', ck_kaya(AKSAM, isikl=lambda u: .5 * yum(cl(u / 2)), yosun=lambda u: .6, gun=(1450, 560), su=('#7A5A70', '#1A2444'))),
        ('Hadiste', ck_kitap()),
        ('Keşke', ck_yol_ayrimi(SAFAK, (960, 520)), 1.0),
    ])


def s16(c, t, d, k):
    kurgu(c, t, d, k, [
        (0, ck_kartlar((-2, -2, -2), vurgu=('gemi', 'duvar'))),
        ('Sıradaki', ck_magara),
        ('Kaçırmamak', ck_abone),
    ])


SAHNELER = [dict(ciz=f) for f in (s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13, s14, s15, s16)]
SAHNELER[0].update(bas=.10)
SAHNELER[1].update(gecis='siyah', bas=1.5, son=.9)
SAHNELER[8].update(gecis='siyah', gs=.9)
SAHNELER[10].update(gecis='siyah', gs=.9, bas=.6)
SAHNELER[14].update(bas=.6)
KUYRUK = 9.0
SOZ = {2: ['', 'Hz. Musa'], 3: ['Hz. Musa'], 4: ['Hz. Musa', 'Genç yardımcı', 'Hz. Musa'], 5: ['Hz. Musa', 'Hızır', 'Hz. Musa'], 6: ['Hızır'],
       7: ['Hz. Musa', 'Hızır', 'Hz. Musa'], 8: ['Hz. Musa', 'Hızır', 'Hz. Musa'], 9: ['Hz. Musa', 'Hızır'], 13: ['Hızır']}

# ------------------------------------------------------------------ ses
OZEL = ('tahta', 'kapan', 'tas', 'damla', 'cikcik', 'topac_dus', 'parla', 'capa')


def efekt(tur):
    r = np.random.default_rng(len(tur) * 13)
    e = S._e
    if tur == 'tahta':  # sökülen tahta
        u = e(1.1)
        x = np.zeros(len(u))
        for t0, f, g in ((0, 210, 1), (.05, 340, .8), (.12, 160, .9), (.20, 480, .5)):
            w = np.clip(u - t0, 0, None)
            x += g * (np.sin(2 * np.pi * f * w) * np.exp(-w * 26) + .9 * S.bant(r.normal(0, 1, len(u)), 700, 5200, 2) * np.exp(-w * 42)) * (u >= t0)
        return x / np.abs(x).max()
    if tur == 'kapan':  # ağır kapı
        u = e(1.2)
        x = np.sin(2 * np.pi * (62 * u + 30 / 16 * (1 - np.exp(-16 * u)))) * np.exp(-u * 8) + .5 * S.bant(r.normal(0, 1, len(u)), 200, 2200, 2) * np.exp(-u * 30)
        return x / np.abs(x).max()
    if tur == 'tas':  # yerine oturan taşlar
        u = e(2.4)
        x = np.zeros(len(u))
        for i in range(13):
            t0 = 1.9 * i / 13 + .05 * r.random()
            w = np.clip(u - t0, 0, None)
            x += (.5 + .5 * r.random()) * (np.sin(2 * np.pi * (110 + 60 * r.random()) * w) + .8 * S.bant(r.normal(0, 1, len(u)), 300, 2600, 2)) * np.exp(-w * 24) * (u >= t0)
        x += .5 * S.alcak(r.normal(0, 1, len(u)), 160, 3) * 6 * np.sin(np.pi * np.clip(u / 2.2, 0, 1))
        return x / np.abs(x).max() * .9
    if tur == 'damla':
        u = e(1.2)
        f = 700 + 900 * np.exp(-u * 20)
        return np.sin(2 * np.pi * np.cumsum(f) / S.SR) * np.exp(-u * 9) * .8
    if tur == 'cikcik':
        u = e(1.3)
        x = np.zeros(len(u))
        for t0, f0 in ((0, 4200), (.16, 4700), (.42, 4300), (.55, 4900), (.70, 4400)):
            w = np.clip(u - t0, 0, None)
            z = np.sin(np.pi * np.clip(w / .085, 0, 1)) ** 2 * (w < .085)
            x += z * np.sin(2 * np.pi * np.cumsum(f0 + 900 * np.sin(2 * np.pi * 21 * w)) / S.SR)
        return x * .45
    if tur == 'topac_dus':
        u = e(1.4)
        x = np.zeros(len(u))
        for t0, g in ((0, 1), (.17, .6), (.29, .4), (.37, .25), (.43, .15)):
            w = np.clip(u - t0, 0, None)
            x += g * (np.sin(2 * np.pi * 520 * w) + .6 * np.sin(2 * np.pi * 1240 * w)) * np.exp(-w * 45) * (u >= t0)
        return x * .7
    if tur == 'parla':  # yükselen ışıltı
        u = e(2.6)
        x = np.zeros(len(u))
        for i, n in enumerate((74, 77, 81, 86, 89)):
            w = np.clip(u - i * .10, 0, None)
            x += np.sin(2 * np.pi * S.hz(n) * w) * np.exp(-w * 2.4) * (u >= i * .10) * np.minimum(1, w / .02)
        return x * .22
    if tur == 'capa':
        u = e(.7)
        x = np.zeros(len(u))
        for t0 in (0, .28):
            w = np.clip(u - t0, 0, None)
            x += (np.sin(2 * np.pi * 900 * w) * np.exp(-w * 60) + np.sin(2 * np.pi * 210 * w) * np.exp(-w * 30)) * (u >= t0)
        return x * .7
    raise KeyError(tur)


EFEKT = [(0, 'deliyor', 'tahta', 1.1, .1), (0, 'deliyor', 'gum', .8, .1), (0, 'Sonra', 'ters', .4, -.6), (0, 'Sonra', 'topac_dus', .8, 1.9), (0, 'onarıyor', 'tas', .7),
         (0, 'Üç olay', 'kagit', .7), (0, 'Üç olay', 'kagit', .7, .35), (0, 'Üç olay', 'kagit', .7, .7), (0, 'O yolcu', 'gum', .7), (0, 'Ve üç', 'kagit', .6, .5),
         (0, 'Ve üç', 'kagit', .6, .8), (0, 'Ve üç', 'kagit', .6, 1.1), (1, .1, 'parla', .9), (1, .1, 'gum', .7), (2, 'Oysa', 'ters', .3, -.8), (2, 'kul', 'parla', .7),
         (3, 'Verilen', 'damla', .5), (4, 'balık denize', 'dalga', 1.0, 1.0), (4, 'balık denize', 'damla', .6, 1.0), (4, 'hatırladı', 'gum', .6), (4, 'Aradığımız', 'parla', .8),
         (5, 'Hadislerdeki', 'parla', .8), (5, 'sorma', 'gum', .9), (6, 'Kıyıda', 'marti', .5), (6, 'Hadise', 'yelken', .7), (6, 'kondu', 'cikcik', .6), (6, 'gagasını', 'damla', .8, .5),
         (6, 'gagasını', 'damla', .5, .9), (7, 'söküverdi', 'tahta', 1.3, .1), (7, 'söküverdi', 'gum', 1.0, .1), (7, 'Musa dayanamadı', 'dalga', 1.0), (7, 'Unuttum', 'ufle', .9),
         (8, 'hayatına', 'topac_dus', .8, .3), (8, 'hayatına', 'gum', .9, .5), (8, 'Musa sarsıldı', 'gok', .7), (8, 'Bundan', 'ufle', .9), (9, 'Kimse', 'kapan', 1.0, 1.1),
         (9, 'Kapılar', 'kapan', .7, .3), (9, 'Kapılar', 'kapan', .6, .7), (9, 'Kapılar', 'kapan', .5, 1.1), (9, 'doğrulttu', 'tas', 1.0), (9, 'Bu üçüncüydü', 'ufle', .9, .5),
         (9, 'İşte', 'gum', .7), (10, .1, 'kagit', .6), (10, .4, 'kagit', .6), (10, .7, 'kagit', .6), (11, 'Önce', 'marti', .4), (11, 'Ama ileride', 'gum', 1.0), (11, 'zorla', 'gok', .4),
         (11, 'Bir tahta', 'capa', .9, .2), (11, 'Bir tahta', 'capa', .9, 1.0), (12, 'Çocuğun', 'gok', .5, .6), (12, 'Rablerinin', 'parla', .6), (12, 'Hiçbir', 'gum', .6),
         (13, 'hazine', 'parla', .7, .4), (13, 'Duvar yıkılsaydı', 'tas', .8), (13, 'Duvar yıkılsaydı', 'gok', .4), (13, 'hazinelerini', 'kilit', .8), (13, 'hazinelerini', 'parla', .8, .4),
         (14, .3, 'kagit', .7), (14, .8, 'kagit', .7), (14, 1.3, 'kagit', .7), (14, 'Bizim', 'gok', .5), (14, 'Bir kapı', 'kapan', 1.0, 1.0), (14, 'Yalnızca', 'parla', .7, 1.5),
         (15, 'Samandağ', 'kilit', .5, .2), (15, 'Asi', 'dalga', .7), (15, 'Keşke', 'parla', .5), (16, 'Sıradaki', 'gum', .7), (16, 'abone', 'can', .5)]
YOGUNLUK = [(0, 0, .55), (0, 'Üç olay', .75), (0, 'Ve üç', .55), (1, .1, .9), (1, 'Bazı', .5), (2, 'Hadise', .40), (2, 'İki denizin', .75), (3, 'Verilen', .35), (3, 'Gerekirse', .75),
            (4, 'Bir', .35), (4, 'sularda', .75), (4, 'Yemeğimizi', .35), (4, 'Kendi', .8), (5, 'Kayanın', .45), (5, 'Hadislerdeki', .8), (5, 'Cevap', .35), (5, 'Hızır’ın', .15),
            (6, 'Kıyıda', .6), (6, 'Hızır dedi', .85), (7, 'Sonra', .25), (7, 'söküverdi', .75), (7, 'sakindi', .3), (8, 'Yola', .25), (8, 'hayatına', .05), (8, 'Musa sarsıldı', .30),
            (8, 'Bundan', .4), (9, 'Sonunda', .45), (9, 'Kapılar', .3), (9, 'doğrulttu', .85), (9, 'İşte', .5), (10, 'Burada', .15), (10, 'Çünkü', .5), (11, 'Önce', .5), (11, 'Ama ileride', .8),
            (11, 'Yoksulların', .6), (11, 'Bir tahta', .9), (12, 'Sonra', .25), (12, 'Çocuğun', .4), (12, 'Rablerinin', .6), (12, 'Müfessirler', .3), (12, 'Hiçbir', .15), (13, 'Ve duvar', .5),
            (13, 'Duvar yıkılsaydı', .4), (13, 'Oysa', .85), (13, 'Hızır son', .5), (14, 'Üç', .5), (14, 'Bizim', .45), (14, 'Yalnızca', 1.0), (15, 'Peki', .5), (15, 'Keşke', .85), (16, 'Sen', .6), (16, -3.0, .9)]
RUZGAR = [(0, 0, .2), (2, 0, .35), (4, 0, .2), (8, 0, .5), (8, 'hayatına', .8), (9, 0, .4), (10, 0, .05), (12, 0, .4), (13, 'Duvar yıkılsaydı', .6), (14, 'Bizim', .7), (14, 'Yalnızca', .3), (16, 0, .1)]
DENIZ = [(0, 0, 1), (0, 'Sonra', .8), (0, 'En sonunda', .05), (2, 'Oysa', .05), (2, 'İki denizin', .8), (3, 0, .1), (4, 0, .7), (4, 'sularda', 1), (4, 'Yeniden', .1), (4, 'Musa’nın', .6), (5, 0, .6),
         (5, 'Hızır’ın', .2), (6, 0, .8), (7, 0, 1), (7, -.5, .7), (8, 0, .05), (10, 0, .05), (11, 0, .8), (11, -.3, .8), (12, 0, .02), (13, 'Hızır son', .5), (14, 0, .1), (14, 'Gemi', .8), (14, 'Bizim', 1),
         (14, 'Bir kapı', .1), (15, 0, .6), (15, 'Hadiste', .15), (16, 0, .05)]
MAJOR = (14, 'Yalnızca')


def kapak(c):
    """1280x720 kapak (1920x1080 çizilir): delinen gemi, sağ alt köşe boş (süre etiketi)"""
    gok(c, ['#101B40', '#6A3A62', '#FF9A4A'], [0, .46, .74])
    yildizlar(c, 1, .5)
    gunes(c, 1560, 560, 96, '#FFE9B0', '#FF9A4A')
    bulutlar(c, 4, '#D9788A', .55, 6, 40, 380, tohum=2)
    deniz(c, 1, 700, ust='#A25A60', alt='#1A2042', kat=5, y1=820, parla=(1560, '#FFE0A8', .9))
    with kon(c, 1230, 800, 1.30, -5):
        gemi(c, 1.2, delik=1, insanlar=YUK, su=1)
    isik(c, 1390, 752, 330, '#FFF0B0', .30)
    with kon(c, 1230, 800, 1.30, -5):
        c.drawCircle(120, -38, 118, cz('#FFE27A', 11))
    deniz(c, 3, 846, ust='#5A3A5C', alt='#0E1430', kat=5, gen_=1.3)
    c.drawRect(skia.Rect(0, 0, W, H), by('#000', 1, shader=dg(0, 0, 1150, 0, [('#070B1E', .92), ('#070B1E', .6), ('#070B1E', 0)], [0, .55, 1])))
    yaz(c, 'NEDEN', 90, 430, 'anton', 290, '#FFFFFF', 1, hiza='sol', golge=1)
    yaz(c, 'DELDİ?', 90, 760, 'anton', 290, '#FFD23F', 1, hiza='sol', golge=1)
