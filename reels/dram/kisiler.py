"""Karakterler: Zehra (genç/yaşlı), Kerem, Şef İsmail, genç şef, çocuklar. Yerel (0,0) = ayak/zemin ortası, y yukarı eksi."""
import math

import skia

from .cizim import *  # noqa: F401,F403
from .cizim import by, cz, dg, rg, yl, kon, kar_renk, lp, cl, katman, egri

TEN_Y, TEN_G = '#E8B994', '#F0C3A0'


def _kirp(c, yol):
    c.save()
    c.clipPath(yol, True)


def yuz(c, r=56, ten=TEN_G, goz='acik', bak=(0, 0), yasli=0.0, agiz='duz', yas=0.0, kas='#4A2F25', isikyon=1, biyik=None,
        gozluk=False, kirp=0.0, kas_h=0.0, allik=.5):
    """yüz: (0,0) merkez. r: yarı genişlik. goz: acik / kapali. yas: gözyaşı 0-1"""
    s = r / 56
    with kon(c, 0, 0, s):
        kafa = yl('M -54 -30 C -54 -78 54 -78 54 -30 C 56 6 46 34 26 54 C 14 66 -14 66 -26 54 C -46 34 -56 6 -54 -30 Z')
        c.drawPath(kafa, by(ten))
        _kirp(c, kafa)
        # ışık ve gölge
        c.drawRect(skia.Rect(-70, -90, 70, 80), by('#000', .55, shader=dg(-50 * isikyon, -10, 56 * isikyon, 14, [('#7A3B46', .75), ('#7A3B46', 0), ('#FFE2B8', .45)], [0, .55, 1])))
        c.drawOval(skia.Rect(-60, 34, 60, 90), by('#7A3B46', .25, bulan=10))
        for x in (-31, 31):
            c.drawCircle(x, 19, 15, by('#E2574C', .42 * allik * 2 * .6, bulan=7))
        c.restore()
        if yasli > 0:
            k = cz('#8E4F45', 1.7, .55 * yasli)
            for m in (-1, 1):
                with kon(c, 0, 0, 1, sx=m):
                    c.drawPath(yl('M 21 14 C 25 22 26 31 22 40'), k)       # gülme çizgisi
                    c.drawPath(yl('M 43 -7 C 47 -9 49 -10 52 -14'), k)      # göz kenarı
                    c.drawPath(yl('M 43 -3 C 47 -2 49 -2 52 -2'), k)
                    c.drawPath(yl('M 12 6 C 18 11 27 11 34 7'), cz('#8E4F45', 1.6, .42 * yasli))
            c.drawPath(yl('M -20 -47 C -8 -51 8 -51 20 -47'), cz('#8E4F45', 1.6, .4 * yasli))
            c.drawPath(yl('M -16 -39 C -6 -42 6 -42 16 -39'), cz('#8E4F45', 1.4, .35 * yasli))
        # kaşlar
        for m in (-1, 1):
            with kon(c, 0, -kas_h * 3, 1, sx=m):
                c.drawPath(yl(f'M 11 {-25 - 7 * kas_h:.1f} C 18 -31 29 -30 37 -24'), cz(kas, 4.4 - 1.2 * yasli, .9))
        # gözler
        kapali = goz == 'kapali' or kirp > .75
        for m in (-1, 1):
            x = 24 * m
            if kapali:
                c.drawPath(yl(f'M {x-11} -7 C {x-6} -1 {x+6} -1 {x+11} -7'), cz('#3A2028', 3.6))
                for d in (-7, 0, 7):
                    c.drawLine(x + d, -3.2, x + d * 1.25, 2.2, cz('#3A2028', 1.8))
            else:
                h = 9.5 * (1 - kirp)
                c.drawOval(skia.Rect(x - 8.2, -8 - h, x + 8.2, -8 + h), by('#FFF6EC'))
                bx, by_ = x + bak[0] * 3.2, -8 + bak[1] * 3.0
                c.save()
                c.clipRect(skia.Rect(x - 9, -8 - h, x + 9, -8 + h), True)
                c.drawOval(skia.Rect(bx - 6.4, by_ - 7.6, bx + 6.4, by_ + 7.6), by('#2B1A22'))
                c.drawCircle(bx + 2.2, by_ - 3, 2.3, by('#FFFFFF', .95))
                c.drawCircle(bx - 2.4, by_ + 3, 1.2, by('#FFFFFF', .55))
                c.restore()
                c.drawPath(yl(f'M {x-10.5} {-8-h*.55:.1f} C {x-6} {-10-h:.1f} {x+6} {-10-h:.1f} {x+10.5} {-8-h*.55:.1f}'), cz('#3A2028', 3.4))
                if yas > 0:
                    c.drawPath(yl(f'M {x-7} {-8+h-1:.1f} C {x-3} {-7+h+1.5:.1f} {x+3} {-7+h+1.5:.1f} {x+7} {-8+h-1:.1f}'), cz('#CFE9FF', 2.6, .9 * min(1, yas * 3)))
        # burun
        c.drawPath(yl('M 1 -6 C 7 6 11 12 6 16 C 2 19 -4 18 -7 15'), cz('#A85B4C', 2.8, .75))
        # ağız
        d = {'duz': 'M -11 33 C -5 35 5 35 11 33', 'gulumse': 'M -15 29 C -8 39 8 39 15 29', 'uzgun': 'M -11 35.5 C -5 32 5 32 11 35.5',
             'konus': 'M -9 30 C -6 28 6 28 9 30 C 8 40 -8 40 -9 30 Z'}[agiz]
        if agiz == 'konus':
            c.drawPath(yl(d), by('#6E2430'))
        else:
            c.drawPath(yl(d), cz('#8C3B3E', 3.2, .9))
        if biyik:
            c.drawPath(yl('M 0 20 C -10 16 -24 20 -31 31 C -22 33 -10 31 0 27 C 10 31 22 33 31 31 C 24 20 10 16 0 20 Z'), by(biyik))
        if gozluk:
            for x in (-24, 24):
                c.drawCircle(x, -7, 16.5, cz('#2A2233', 2.6, .95))
                c.drawPath(yl(f'M {x-9} -15 L {x-3} -19'), cz('#FFFFFF', 2, .6))
            c.drawPath(yl('M -8 -9 C -4 -13 4 -13 8 -9'), cz('#2A2233', 2.6))
        if yas > 0:
            for x, gec in ((26, 0), (-25, .45)):
                q = cl((yas - gec) / (1 - gec) if gec < 1 else 0)
                if q <= 0:
                    continue
                y1 = 4 + 42 * q
                c.drawPath(yl(f'M {x} 2 C {x+4} 12 {x+3} 24 {x-1} {y1:.1f}'), cz('#DDF0FF', 3.0, .55))
                c.drawCircle(x - 1, y1, 4.6, by('#EAF6FF', .95))
                c.drawCircle(x - 2.2, y1 - 1.4, 1.5, by('#FFFFFF'))


def _cicek(c, x, y, r, h, a=.8):
    for k in range(5):
        an = k * 1.2566
        c.drawCircle(x + r * math.cos(an), y + r * math.sin(an), r * .62, by(h, a))
    c.drawCircle(x, y, r * .5, by('#FFD98A', a))


def yazma(c, yasli=1.0, isikyon=1):
    """baş örtüsü: (0,0) = yüz merkezi (r=56). Yüzün arkası + çerçevesi iki parça: arka önce çağrılır."""
    ana, golge = '#F3E7D7', '#B9A7B8'
    dis = yl('M 0 -104 C -58 -106 -88 -62 -84 -10 C -82 30 -74 58 -96 98 C -60 112 -30 92 0 92 C 30 92 60 112 96 98 C 74 58 82 30 84 -10 C 88 -62 58 -106 0 -104 Z')
    ic = yl('M 0 -58 C -34 -58 -49 -40 -50 -14 C -50 18 -34 52 0 62 C 34 52 50 18 50 -14 C 49 -40 34 -58 0 -58 Z')
    p = skia.Op(dis, ic, skia.kDifference_PathOp)
    c.drawPath(p, by(ana))
    _kirp(c, p)
    c.drawRect(skia.Rect(-110, -120, 110, 130), by('#000', .9, shader=dg(-90 * isikyon, 0, 95 * isikyon, 10, [(golge, .95), (golge, .15), ('#FFF3D6', .55)], [0, .55, 1])))
    for x, y, r in ((-62, -60, 5.5), (-40, -86, 5), (0, -90, 5.5), (38, -84, 5), (62, -56, 5.5), (-70, -10, 5), (71, -8, 5), (-66, 42, 5.5),
                    (66, 44, 5.5), (-52, 82, 5), (52, 82, 5), (-20, -76, 4), (21, -76, 4)):
        _cicek(c, x, y, r, '#C98BA0', .75)
    # kat gölgeleri
    for m in (-1, 1):
        with kon(c, 0, 0, 1, sx=m):
            c.drawPath(yl('M 47 28 C 58 50 62 72 84 96'), cz('#8E7A94', 4, .45, bulan=2))
            c.drawPath(yl('M 30 -62 C 52 -50 62 -26 60 4'), cz('#8E7A94', 5, .30, bulan=3))
    c.restore()
    # oya (dantel kenar)
    for i in range(30):
        an = math.pi * 2 * i / 30
        x, y = 50.5 * math.cos(an), -1 + 60 * math.sin(an)
        if y > -20:
            x *= 1 - .20 * max(0, (y - 5) / 60)
        c.drawCircle(x, y, 2.7, by('#FFFFFF', .85))
        if i % 3 == 0:
            c.drawCircle(x * 1.05, y * 1.05, 2.4, by('#D9718A', .9))


def zehra_bas(c, yasli=1.0, isikyon=1, sac=None, **kw):
    """(0,0) = yüz merkezi"""
    sac = sac or kar_renk('#3A2420', '#D9D4DA', yasli)
    kw.setdefault('kas', kar_renk('#4A2F25', '#A59AA3', yasli))
    c.drawPath(yl('M -60 -40 L 60 -40 L 60 70 L -60 70 Z'), by('#8E7A94'))
    yuz(c, 56, kar_renk(TEN_G, TEN_Y, yasli), yasli=yasli, isikyon=isikyon, **kw)
    c.drawPath(yl('M -50 -22 C -48 -50 -30 -62 -2 -60 C -18 -50 -38 -42 -48 -16 Z'), by(sac))
    c.drawPath(yl('M 50 -22 C 48 -50 30 -62 -2 -60 C 16 -52 40 -42 48 -16 Z'), by(sac))
    c.drawPath(yl('M -6 -58 C -22 -52 -36 -42 -44 -26'), cz(kar_renk(sac, '#FFFFFF', .35), 2, .6))
    c.drawPath(yl('M 4 -58 C 20 -52 36 -42 44 -26'), cz(kar_renk(sac, '#FFFFFF', .35), 2, .6))
    yazma(c, yasli, isikyon)


def zehra_otur(c, t=0.0, yasli=1.0, orme=1.0, isikyon=1, atki_boy=1.0, bas_a=0.0, bas_y=0.0, el_bos=False, sis_yerde=False, hirka='#3F4C78',
               **yk):
    """bankta oturan Zehra (önden). orme: örgü hareketi. atki_boy: kucaktan yere inen örgü (0-1)"""
    nef = math.sin(t * 1.7) * 2.2
    etek, sal = '#4B2E52', kar_renk('#7C6AA0', '#6D6690', yasli)
    # botlar
    for x in (-52, 52):
        c.drawPath(yl(f'M {x-30} -34 L {x-30} -10 C {x-32} 6 {x+32} 6 {x+30} -10 L {x+30} -34 Z'), by('#2A1C2B'))
    # etek
    e = yl('M -118 -236 C -152 -214 -160 -178 -154 -146 C -148 -100 -138 -60 -132 -22 C -60 -8 60 -8 132 -22 C 138 -60 148 -100 154 -146 C 160 -178 152 -214 118 -236 Z')
    c.drawPath(e, by(etek))
    _kirp(c, e)
    c.drawRect(skia.Rect(-170, -240, 170, 0), by('#000', .8, shader=dg(-150 * isikyon, 0, 150 * isikyon, 0, [('#150E26', .75), ('#150E26', 0), ('#FFC98A', .32)], [0, .6, 1])))
    for i in range(26):
        _cicek(c, -140 + (i * 67) % 290, -218 + (i * 41) % 200, 5, '#B56A86', .55)
    c.drawOval(skia.Rect(-140, -262, 140, -196), by('#150E26', .35, bulan=12))
    for x in (-66, 0, 66):
        c.drawPath(yl(f'M {x} -150 C {x*1.1} -100 {x*1.2} -60 {x*1.25} -16'), cz('#150E26', 6, .30, bulan=4))
    c.restore()
    # gövde + hırka
    with kon(c, 0, nef * .5):
        g = yl('M -70 -440 C -118 -424 -140 -370 -146 -300 C -148 -262 -136 -226 -112 -212 C -40 -196 40 -196 112 -212 C 136 -226 148 -262 146 -300 C 140 -370 118 -424 70 -440 Z')
        c.drawPath(g, by(hirka))
        _kirp(c, g)
        c.drawRect(skia.Rect(-160, -450, 160, -190), by('#000', .85, shader=dg(-140 * isikyon, 0, 140 * isikyon, 0, [('#0E1230', .8), ('#0E1230', 0), ('#FFCF96', .42)], [0, .55, 1])))
        for k in range(12):
            x = -140 + k * 25
            c.drawPath(yl(f'M {x} -446 C {x*1.05:.0f} -360 {x*1.05:.0f} -300 {x} -196'), cz('#0E1230', 2, .18))
        c.restore()
        # omuz şalı
        s = yl('M -64 -446 C -120 -432 -146 -390 -152 -344 C -100 -330 -40 -352 0 -318 C 40 -352 100 -330 152 -344 C 146 -390 120 -432 64 -446 Z')
        c.drawPath(s, by(sal))
        _kirp(c, s)
        c.drawRect(skia.Rect(-160, -450, 160, -300), by('#000', .85, shader=dg(-140 * isikyon, 0, 140 * isikyon, 0, [('#151238', .7), ('#151238', 0), ('#FFDDB0', .45)], [0, .55, 1])))
        for k in range(-7, 8):
            c.drawPath(yl(f'M {k*22} -450 L {k*25} -310'), cz('#FFFFFF', 1.6, .10))
        for k in range(5):
            y = -430 + k * 24
            c.drawPath(yl(f'M -160 {y+16} C -60 {y-4} 60 {y-4} 160 {y+16}'), cz('#1A1640', 2, .20))
        c.restore()
        for k in range(17):
            x = -148 + k * 18.5
            y = -342 + 22 * (1 - abs(abs(x) / 74 - 1)) * -.4 + (24 * math.exp(-(x / 30) ** 2))
            c.drawLine(x, y, x + 1.5, y + 13, cz(sal, 3, .9))
        # kollar
        for m in (-1, 1):
            d = math.sin(t * 5.2 + (0 if m > 0 else 2.1)) * 4 * orme
            with kon(c, 0, 0, 1, sx=m):
                c.drawPath(yl(f'M 128 -330 C 146 -290 120 -254 {48+d*.4:.1f} {-262+d:.1f}'), cz('#1B2147', 50, .35, bulan=5))
                c.drawPath(yl(f'M 126 -336 C 144 -296 118 -262 {50+d*.4:.1f} {-270+d:.1f}'), cz(kar_renk(hirka, '#FFFFFF', .05), 46))
                c.drawPath(yl(f'M 118 -350 C 132 -304 112 -276 {54+d*.4:.1f} {-284+d:.1f}'), cz('#FFFFFF', 5, .10, bulan=2))
                c.drawPath(yl(f'M {58+d*.4:.1f} {-292+d:.1f} L {54+d*.4:.1f} {-248+d:.1f}'), cz(kar_renk(hirka, '#0E1230', .35), 9))
        # örgü + şişler + eller
        if not el_bos:
            if atki_boy > 0:
                boy = lp(-262, 0, atki_boy)
                pts = [(math.sin(t * 5.2) * 1.5 * orme, -282), (0, -250), (3, -214), (5, -170), (2, -120), (-3, -60), (0, -4)]
                pts = [p for p in pts if p[1] <= boy] or pts[:2]
                if len(pts) < 2:
                    pts = [(0, -282), (0, -240)]
                from .cizim import atki
                yog = []
                for a_, b_ in zip(pts, pts[1:]):
                    for q in range(6):
                        yog.append((lp(a_[0], b_[0], q / 6), lp(a_[1], b_[1], q / 6)))
                yog.append(pts[-1])
                atki(c, yog, 88, sutun=9, sacak=False, golge=.4)
            for m in (-1, 1):
                d = math.sin(t * 5.2 + (0 if m > 0 else 2.1)) * 4 * orme
                with kon(c, 0, 0, 1, sx=m):
                    c.drawLine(56, -262 + d, -62 + d, -330 + d * 2.2, cz('#1A1020', 8, .35, bulan=2))
                    c.drawLine(56, -264 + d, -62 + d, -332 + d * 2.2, cz('#D9C6A8', 5.5))
                    c.drawLine(54, -266 + d, -60 + d, -333 + d * 2.2, cz('#FFFFFF', 1.6, .7))
                    c.drawCircle(-62 + d, -332 + d * 2.2, 5.5, by('#C9A66B'))
            c.drawPath(yl('M -44 -286 C -20 -292 20 -292 44 -286'), cz('#FF7A74', 7, .95))
        for m in (-1, 1):
            d = math.sin(t * 5.2 + (0 if m > 0 else 2.1)) * 4 * orme
            ten = kar_renk(TEN_G, TEN_Y, yasli)
            with kon(c, 0, d + (16 if el_bos else 0), 1, sx=m):
                c.drawPath(yl('M 62 -290 C 44 -300 26 -294 24 -280 C 22 -262 40 -250 60 -254 Z'), by(ten))
                c.drawPath(yl('M 28 -286 C 34 -282 40 -280 48 -280 M 26 -276 C 34 -272 40 -270 50 -270 M 30 -266 C 38 -262 44 -262 52 -262'), cz('#A8604F', 2, .6))
        # baş
        with kon(c, 0, -512 + bas_y + nef * .5, 1, bas_a):
            zehra_bas(c, yasli, isikyon, **yk)


def zehra_ayakta(c, t=0.0, yasli=1.0, isikyon=1, omuz_atki=True, **kw):
    """önden, ayakta yaşlı Zehra; omzundan kırmızı atkı sarkar"""
    for x in (-46, 46):
        c.drawPath(yl(f'M {x-30} -34 L {x-30} -10 C {x-32} 6 {x+32} 6 {x+30} -10 L {x+30} -34 Z'), by('#2A1C2B'))
    e = yl('M -112 -392 C -140 -300 -142 -140 -128 -20 C -60 -4 60 -4 128 -20 C 142 -140 140 -300 112 -392 Z')
    c.drawPath(e, by('#4B2E52'))
    _kirp(c, e)
    c.drawRect(skia.Rect(-170, -400, 170, 0), by('#000', .8, shader=dg(-150 * isikyon, 0, 150 * isikyon, 0, [('#150E26', .75), ('#150E26', 0), ('#FFC98A', .32)], [0, .6, 1])))
    for i in range(34):
        _cicek(c, -140 + (i * 67) % 290, -380 + (i * 41) % 360, 5, '#B56A86', .55)
    c.restore()
    c.save()
    c.translate(0, -168)
    c.clipRect(skia.Rect(-400, -900, 400, -196))
    kw.setdefault('el_bos', True)
    zehra_otur(c, t, yasli, isikyon=isikyon, **kw)
    c.restore()
    if omuz_atki:
        from .cizim import atki
        sal = math.sin(t * 1.4) * 5
        for m, boy in ((-1, 250), (1, 330)):
            pts = [(62 * m + (sal * (q / 14) ** 2), -588 + boy * q / 14) for q in range(15)]
            atki(c, pts, 60, sutun=7, golge=.4)


def zehra_ayakta_arka(c, t=0.0, yasli=0.0, hirka='#3F4C78', kol=0.0):
    """arkadan, ayakta (tren giderken). kol: el sallama 0-1"""
    c.drawPath(yl('M -96 -330 C -118 -200 -122 -90 -112 -10 C -50 6 50 6 112 -10 C 122 -90 118 -200 96 -330 Z'), by('#4B2E52'))
    if kol > 0:
        a = -150 + 12 * math.sin(t * 6)
        with kon(c, 84, -500, 1, a * kol + 10):
            c.drawLine(0, 0, 0, 150, cz(hirka, 44))
            c.drawCircle(0, 178, 19, by(TEN_G))
    c.drawPath(yl('M -60 -560 C -112 -540 -128 -470 -128 -380 C -126 -320 -116 -290 -100 -280 C -40 -266 40 -266 100 -280 C 116 -290 126 -320 128 -380 C 128 -470 112 -540 60 -560 Z'), by(hirka))
    c.drawPath(yl('M -60 -560 C -112 -540 -128 -470 -128 -380 C -126 -320 -116 -290 -100 -280 C -40 -266 40 -266 100 -280 C 116 -290 126 -320 128 -380 C 128 -470 112 -540 60 -560 Z'),
               by('#000', .8, shader=dg(-128, 0, 128, 0, [('#0E1230', .75), ('#0E1230', .1), ('#FFCF96', .45)], [0, .6, 1])))
    b = yl('M 0 -742 C -62 -744 -84 -690 -80 -640 C -78 -600 -92 -566 -118 -520 C -70 -500 -26 -470 0 -430 C 26 -470 70 -500 118 -520 C 92 -566 78 -600 80 -640 C 84 -690 62 -744 0 -742 Z')
    c.drawPath(b, by('#F3E7D7'))
    c.save()
    c.clipPath(b, True)
    c.drawRect(skia.Rect(-130, -750, 130, -420), by('#000', .9, shader=dg(-110, 0, 110, 0, [('#8E7A94', .95), ('#8E7A94', .2), ('#FFF3D6', .6)], [0, .6, 1])))
    for i in range(16):
        _cicek(c, -100 + (i * 53) % 205, -725 + (i * 37) % 270, 5.5, '#C98BA0', .7)
    c.restore()


def _sapka(c, isikyon=1, bant='#D8AE55', renk='#232B52'):
    """şef kasketi: (0,0) yüz merkezi r=56"""
    c.drawPath(yl('M -58 -36 C -62 -60 -60 -70 -56 -76 L 56 -76 C 60 -70 62 -60 58 -36 C 30 -46 -30 -46 -58 -36 Z'), by(kar_renk(renk, '#000000', .25)))
    c.drawPath(yl('M -56 -72 C -92 -96 -84 -128 -40 -134 C -14 -140 14 -140 40 -134 C 84 -128 92 -96 56 -72 C 24 -84 -24 -84 -56 -72 Z'), by(renk))
    c.drawPath(yl('M -56 -72 C -92 -96 -84 -128 -40 -134 C -14 -140 14 -140 40 -134 C 84 -128 92 -96 56 -72 C 24 -84 -24 -84 -56 -72 Z'),
               by('#000', .8, shader=dg(-90 * isikyon, 0, 90 * isikyon, 0, [('#080B1E', .7), ('#080B1E', 0), ('#FFD9A0', .35)], [0, .55, 1])))
    c.drawPath(yl('M -58 -46 C -30 -58 30 -58 58 -46 L 57 -62 C 30 -74 -30 -74 -57 -62 Z'), by(bant))
    c.drawPath(yl('M -56 -40 C -30 -52 30 -52 56 -40 C 64 -30 60 -22 50 -22 C 24 -34 -24 -34 -50 -22 C -60 -22 -64 -30 -56 -40 Z'), by('#12162F'))
    c.drawPath(yl('M -44 -34 C -20 -44 20 -44 44 -34'), cz('#8FA0D8', 2.4, .55))
    c.drawCircle(0, -92, 11, by(bant))
    c.drawCircle(0, -92, 6, cz('#5E4312', 2.2))
    c.drawPath(yl('M -12 -92 C -20 -99 -28 -99 -34 -95 C -28 -90 -20 -87 -12 -89 Z M 12 -92 C 20 -99 28 -99 34 -95 C 28 -90 20 -87 12 -89 Z'), by(bant))


def sef(c, t=0.0, yasli=1.0, fener=0.0, isikyon=1, bas_a=0.0, bas_y=0.0, sapka=True, genc=False, kol_ac=0.0, elde=None, **yk):
    """ayakta istasyon şefi (önden). fener: elinde fener yanma gücü (0 = yok)."""
    nef = math.sin(t * 1.5) * 2
    palto = '#2B3563'
    for x in (-40, 40):
        c.drawPath(yl(f'M {x-26} -210 L {x-24} -14 C {x-30} 6 {x+30} 6 {x+24} -14 L {x+26} -210 Z'), by('#191E3C'))
        c.drawPath(yl(f'M {x-26} -30 L {x-26} -8 C {x-32} 6 {x+32} 6 {x+27} -8 L {x+26} -30 Z'), by('#0F1124'))
    with kon(c, 0, nef * .4):
        # sol kol (ekranda solda)
        c.drawPath(yl('M -104 -470 C -140 -420 -146 -340 -132 -262'), cz(kar_renk(palto, '#000000', .28), 54))
        c.drawCircle(-131, -238, 21, by(kar_renk(TEN_G, TEN_Y, yasli)))
        g = yl('M -62 -552 C -112 -536 -134 -486 -132 -420 C -130 -320 -134 -210 -140 -138 C -60 -118 60 -118 140 -138 C 134 -210 130 -320 132 -420 C 134 -486 112 -536 62 -552 Z')
        c.drawPath(g, by(palto))
        c.save()
        c.clipPath(g, True)
        c.drawRect(skia.Rect(-150, -560, 150, -110), by('#000', .9, shader=dg(-140 * isikyon, 0, 140 * isikyon, 0, [('#080B1E', .8), ('#080B1E', 0), ('#FFCF96', .42)], [0, .55, 1])))
        c.drawPath(yl('M 0 -540 L 0 -110'), cz('#0B0F28', 4, .7))
        c.drawPath(yl('M -140 -296 C -60 -282 60 -282 140 -296 L 140 -268 C 60 -254 -60 -254 -140 -268 Z'), by('#141936', .85))
        c.drawRoundRect(skia.Rect(-20, -298, 20, -254), 5, 5, by('#D8AE55'))
        c.drawRoundRect(skia.Rect(-12, -290, 12, -262), 4, 4, by('#141936'))
        for y in (-470, -410, -350, -220, -165):
            for x in (-36, 36):
                c.drawCircle(x, y, 8.5, by('#D8AE55'))
                c.drawCircle(x - 2, y - 2.5, 3, by('#FFF0C0', .9))
        c.restore()
        # yaka
        for m in (-1, 1):
            with kon(c, 0, 0, 1, sx=m):
                c.drawPath(yl('M 4 -508 L 62 -562 C 78 -540 84 -520 78 -494 L 44 -452 Z'), by(kar_renk(palto, '#FFFFFF', .08)))
                c.drawPath(yl('M 4 -508 L 62 -562 C 78 -540 84 -520 78 -494 L 44 -452 Z'), cz('#0B0F28', 2.5, .5))
        c.drawPath(yl('M -30 -566 L 30 -566 L 0 -500 Z'), by('#EDE6DC'))
        c.drawPath(yl('M -7 -540 L 7 -540 L 5 -496 L -5 -496 Z'), by('#39406B'))
        # sağ kol
        if fener > 0:
            sal_ = math.sin(t * 1.6) * 3
            c.drawPath(yl('M 104 -470 C 150 -430 176 -384 186 -330'), cz(palto, 54))
            c.drawPath(yl('M 118 -470 C 160 -430 182 -390 190 -346'), cz('#FFCF96', 6, .35, bulan=3))
            c.drawCircle(188, -306, 21, by(kar_renk(TEN_G, TEN_Y, yasli)))
            with kon(c, 190, -296, 1, sal_):
                fener_ciz(c, fener, t)
        else:
            c.drawPath(yl('M 104 -470 C 140 -420 146 -340 132 -262'), cz(palto, 54))
            c.drawPath(yl('M 118 -462 C 150 -420 156 -350 144 -280'), cz('#FFCF96', 6, .30, bulan=3))
            c.drawCircle(131, -238, 21, by(kar_renk(TEN_G, TEN_Y, yasli)))
        # boyun + baş
        c.drawPath(yl('M -26 -600 L 26 -600 L 28 -552 C 10 -540 -10 -540 -28 -552 Z'), by(kar_renk(TEN_Y, '#7A3B46', .3)))
        with kon(c, 0, -626 + bas_y + nef * .4, 1, bas_a):
            sef_bas(c, yasli, isikyon, sapka, genc, **yk)


def sef_bas(c, yasli=1.0, isikyon=1, sapka=True, genc=False, **yk):
    sac = '#2A1B1E' if genc else kar_renk('#3A2420', '#D5D2DA', yasli)
    c.drawPath(yl('M -58 -30 C -62 6 -56 22 -48 30 L 48 30 C 56 22 62 6 58 -30 C 60 -90 -60 -90 -58 -30 Z'), by(sac))
    for x in (-56, 56):
        c.drawOval(skia.Rect(x - 9, -14, x + 9, 14), by(kar_renk(kar_renk(TEN_G, TEN_Y, yasli), '#A85B4C', .25)))
    yk.setdefault('kas', '#2A1B1E' if genc else kar_renk('#3A2420', '#C4C0CB', yasli))
    yuz(c, 56, TEN_G if genc else kar_renk(TEN_G, TEN_Y, yasli), yasli=0 if genc else yasli, isikyon=isikyon,
        biyik=None if genc else sac, gozluk=genc, **yk)
    if sapka:
        _sapka(c, isikyon)
    else:
        c.drawPath(yl('M -56 -26 C -60 -92 60 -92 56 -26 C 46 -50 20 -56 -6 -56 C -30 -56 -46 -46 -56 -26 Z'), by(sac))


def sef_arka(c, t=0.0, bas_a=0.0):
    """genç şef, arkadan (omuzdan yukarı); (0,0) = omuz hizası orta"""
    g = yl('M -230 330 C -232 190 -214 92 -132 52 C -84 32 -60 28 -44 8 L 44 8 C 60 28 84 32 132 52 C 214 92 232 190 230 330 Z')
    c.drawPath(g, by('#222B55'))
    c.save()
    c.clipPath(g, True)
    c.drawRect(skia.Rect(-240, 0, 240, 340), by('#000', .9, shader=dg(-220, 0, 220, 0, [('#0A0E24', .85), ('#0A0E24', .25), ('#FFCF96', .30)], [0, .6, 1])))
    c.drawPath(yl('M 0 60 L 0 340'), cz('#0A0E24', 4, .6))
    c.restore()
    c.drawPath(yl('M -74 44 C -40 4 40 4 74 44 C 60 74 -60 74 -74 44 Z'), by('#303C74'))
    c.drawPath(yl('M -74 44 C -40 4 40 4 74 44 C 60 74 -60 74 -74 44 Z'), cz('#0A0E24', 3, .5))
    with kon(c, 0, -52, 1, bas_a):
        for x in (-57, 57):
            c.drawOval(skia.Rect(x - 9, -6, x + 9, 24), by('#C98F72'))
        c.drawPath(yl('M -56 -40 C -62 20 -46 58 -30 66 L 30 66 C 46 58 62 20 56 -40 Z'), by('#2A1B1E'))
        c.drawPath(yl('M -28 52 L 28 52 L 32 80 L -32 80 Z'), by('#C98F72'))
        c.drawPath(yl('M -56 -40 C -58 0 -50 40 -34 58 C -10 66 10 66 34 58 C 50 40 58 0 56 -40 Z'), by('#2A1B1E'))
        c.drawPath(yl('M -58 -26 C -62 -60 -60 -70 -56 -76 L 56 -76 C 60 -70 62 -60 58 -26 C 30 -16 -30 -16 -58 -26 Z'), by('#D8AE55'))
        ust = yl('M -56 -62 C -92 -90 -84 -128 -40 -134 C -14 -140 14 -140 40 -134 C 84 -128 92 -90 56 -62 C 24 -50 -24 -50 -56 -62 Z')
        c.drawPath(ust, by('#232B52'))
        c.drawPath(ust, by('#000', .9, shader=dg(-90, 0, 90, 0, [('#080B1E', .8), ('#080B1E', .1), ('#FFD9A0', .40)], [0, .6, 1])))


def fener_ciz(c, g=1.0, t=0.0):
    """(0,0) tutma halkası; aşağı sarkar"""
    g2 = g * (1 + .06 * math.sin(t * 13) + .04 * math.sin(t * 29))
    c.drawPath(yl('M -26 40 C -26 -6 26 -6 26 40'), cz('#3B3440', 5))
    c.drawPath(yl('M -30 40 L 30 40 L 22 24 L -22 24 Z'), by('#4A4150'))
    c.drawRect(skia.Rect(-26, 40, 26, 104), by(kar_renk('#3A2C2A', '#FFD98F', g)))
    if g > 0:
        c.drawPath(yl('M 0 54 C 13 72 11 92 0 94 C -11 92 -13 72 0 54 Z'), by('#FFF6D8', g))
        c.drawPath(yl('M 0 54 C 13 72 11 92 0 94 C -11 92 -13 72 0 54 Z'), by('#FFB347', g * .8, bulan=9))
    for x in (-26, 0, 26):
        c.drawLine(x, 40, x, 104, cz('#3B3440', 4))
    c.drawPath(yl('M -32 104 L 32 104 L 28 122 L -28 122 Z'), by('#4A4150'))
    if g > 0:
        from .cizim import isik
        isik(c, 0, 74, 300, '#FFB65C', .55 * g2)
        isik(c, 0, 74, 90, '#FFE9B8', .6 * g2)


def kerem(c, t=0.0, kol=0.0, isikyon=1, bavul=True, bas_a=0.0, yarim=False, **yk):
    """genç Kerem, ayakta önden. kol: el sallama 0-1"""
    nef = math.sin(t * 1.8) * 2
    if not yarim:
        for x in (-38, 38):
            c.drawPath(yl(f'M {x-27} -260 L {x-24} -14 C {x-30} 6 {x+30} 6 {x+24} -14 L {x+27} -260 Z'), by('#3C3A4E'))
            c.drawPath(yl(f'M {x-26} -26 C {x-34} 6 {x+34} 6 {x+27} -26 Z'), by('#241A1C'))
        if bavul:
            c.drawRoundRect(skia.Rect(-216, -186, -92, -84), 10, 10, by('#8A5A36'))
            c.drawRoundRect(skia.Rect(-216, -186, -92, -84), 10, 10, cz('#4E2F1A', 5))
            c.drawPath(yl('M -174 -186 C -174 -206 -134 -206 -134 -186'), cz('#4E2F1A', 7))
            c.drawRect(skia.Rect(-196, -186, -186, -84), by('#C79A5E'))
            c.drawRect(skia.Rect(-122, -186, -112, -84), by('#C79A5E'))
    with kon(c, 0, nef * .4):
        c.drawPath(yl('M -100 -470 C -140 -410 -150 -330 -152 -240'), cz('#6B4026', 52))
        c.drawCircle(-153, -214, 20, by(TEN_G))
        g = yl('M -60 -552 C -108 -536 -128 -490 -126 -420 C -124 -350 -126 -280 -130 -226 C -60 -208 60 -208 130 -226 C 126 -280 124 -350 126 -420 C 128 -490 108 -536 60 -552 Z')
        c.drawPath(g, by('#8A5533'))
        c.save()
        c.clipPath(g, True)
        c.drawRect(skia.Rect(-150, -560, 150, -200), by('#000', .9, shader=dg(-130 * isikyon, 0, 130 * isikyon, 0, [('#2A1230', .6), ('#2A1230', 0), ('#FFDDA0', .5)], [0, .55, 1])))
        c.drawPath(yl('M 0 -540 L 0 -205'), cz('#4A2A18', 4, .8))
        for y in (-440, -380, -320, -260):
            c.drawCircle(16, y, 7, by('#E8C48A'))
        c.restore()
        c.drawPath(yl('M -40 -566 L 40 -566 L 22 -486 L 0 -470 L -22 -486 Z'), by('#EFE3D0'))
        for m in (-1, 1):
            with kon(c, 0, 0, 1, sx=m):
                c.drawPath(yl('M 6 -480 L 56 -566 C 80 -548 88 -520 82 -494 L 40 -430 Z'), by('#A56B43'))
        if kol > 0:
            a = 168 + 14 * math.sin(t * 7)
            with kon(c, 102, -478, 1, lp(-10, -a, kol)):
                c.drawLine(0, 0, 0, 150, cz('#8A5533', 50))
                c.drawPath(yl('M -18 168 C -22 196 22 196 18 168 Z'), by(TEN_G))
                for k in range(4):
                    c.drawLine(-13 + k * 9, 178, -17 + k * 11.5, 208, cz(TEN_G, 9))
        else:
            c.drawPath(yl('M 100 -470 C 140 -410 150 -330 146 -250'), cz('#8A5533', 52))
            c.drawCircle(146, -224, 20, by(TEN_G))
        c.drawPath(yl('M -24 -600 L 24 -600 L 27 -548 C 10 -530 -10 -530 -27 -548 Z'), by(kar_renk(TEN_G, '#7A3B46', .28)))
        with kon(c, 0, -626 + nef * .4, 1, bas_a):
            kerem_bas(c, isikyon, **yk)


def kerem_bas(c, isikyon=1, **yk):
    sac = '#3B2219'
    c.drawPath(yl('M -58 -30 C -62 6 -56 16 -50 22 L 50 22 C 56 16 62 6 58 -30 C 60 -92 -60 -92 -58 -30 Z'), by(sac))
    for x in (-56, 56):
        c.drawOval(skia.Rect(x - 9, -14, x + 9, 14), by('#E0A585'))
    yk.setdefault('agiz', 'gulumse')
    yuz(c, 56, TEN_G, kas=sac, isikyon=isikyon, **yk)
    c.drawPath(yl('M -58 -20 C -66 -96 -20 -108 8 -100 C 50 -100 66 -66 58 -18 C 52 -40 44 -50 30 -54 C 10 -40 -20 -40 -34 -52 C -46 -46 -54 -36 -58 -20 Z'), by(sac))
    c.drawPath(yl('M -40 -76 C -20 -94 14 -96 38 -78'), cz('#7A4A33', 4, .6, bulan=1))


def cocuk(c, t=0.0, mont='#E8B04A', ten=TEN_G, sac='#3B2219', kosu=0.0, faz=0.0, bere='#5B7DB8', atkili=True, goz='kapali', yon=1):
    """kırmızı atkılı çocuk; kosu: koşma hareketi"""
    from .cizim import atki
    z = abs(math.sin(t * 7 + faz)) * 26 * kosu
    with kon(c, 0, -z, 1, sx=yon):
        for m in (-1, 1):
            d = math.sin(t * 7 + faz + (0 if m > 0 else math.pi)) * 26 * kosu
            c.drawLine(26 * m, -120, 26 * m + d, -26 - abs(d) * .3, cz('#39406B', 40))
            c.drawOval(skia.Rect(26 * m + d - 28, -34 - abs(d) * .3, 26 * m + d + 30, -4 - abs(d) * .3), by('#7A4A33'))
        for m in (-1, 1):
            d = math.sin(t * 7 + faz + (math.pi if m > 0 else 0)) * 30 * kosu
            c.drawLine(74 * m, -250, 104 * m + d * .4, -168 - d * .5 - 26 * kosu, cz(kar_renk(mont, '#000000', .12), 42))
            c.drawCircle(106 * m + d * .4, -156 - d * .5 - 26 * kosu, 20, by('#F3E7D7'))
        g = yl('M -58 -286 C -96 -260 -104 -180 -100 -110 C -50 -92 50 -92 100 -110 C 104 -180 96 -260 58 -286 Z')
        c.drawPath(g, by(mont))
        c.drawPath(g, by('#000', .8, shader=dg(-100, 0, 100, 0, [('#3A1A40', .4), ('#3A1A40', 0), ('#FFF2C8', .5)], [0, .5, 1])))
        c.drawPath(yl('M 0 -280 L 0 -98'), cz('#3A1A40', 3.5, .4))
        with kon(c, 0, -346, 1.12):
            yuz(c, 56, ten, goz=goz, agiz='gulumse', kas=sac, allik=1.0)
            c.drawPath(yl('M -60 -26 C -64 -98 64 -98 60 -26 C 30 -40 -30 -40 -60 -26 Z'), by(bere))
            c.drawPath(yl('M -63 -30 C -30 -46 30 -46 63 -30 L 61 -10 C 30 -26 -30 -26 -61 -10 Z'), by(kar_renk(bere, '#FFFFFF', .35)))
            c.drawCircle(0, -86, 15, by('#FFFFFF', .95))
        if atkili:
            sal = math.sin(t * 7 + faz) * 16 * kosu
            boy = [(38, -272), (60, -240), (70 + sal * .5, -196), (76 + sal, -150)]
            yog = [(lp(a[0], b[0], q / 5), lp(a[1], b[1], q / 5)) for a, b in zip(boy, boy[1:]) for q in range(5)] + [boy[-1]]
            atki(c, yog, 46, sutun=5, golge=.3)
            ust = [(-64 + 128 * q / 14, -286 + 24 * math.sin(math.pi * q / 14)) for q in range(15)]
            atki(c, ust, 46, sutun=5, sacak=False, golge=.3)
