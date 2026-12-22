"""Kırk Metre, 3. bölüm: Son sıra"""
import math

import numpy as np
import skia

from .ortak import *  # noqa: F401,F403
from .kirkmetre1 import _ani, _parcacik
from .kirkmetre2 import _masa_ust
from .kisiler import _sapka, zehra_ayakta
from .ortak import kirpma, bokeh, peron, eller, yuz_yakin, etiket, buyuk, bitis


def s0(c, t, d, k):
    a, b = k('Peki') - .12, k('kimin') - .12
    if t < a:
        yuz_yakin(c, t, 'zehra', 5.0 + .10 * t, y=H * .56, hava='gece', goz='acik', bak=(lp(-.6, .1, yum(t / 1.2)), .1), agiz='duz', kas_h=.8, kirp=kirpma(t, 2.6), kar_n=90,
                  yas=cl((t - 2.2) / 2.4) * .8)
        vinyet(c, .6)
        buyuk(c, ['OĞLU DÖNMEYECEKTİ', 'BİLİYORDU'], 432, t, -1, [78, 150], ['#FFFFFF', '#FF7F78'])
    elif t < b:
        u = (t - a) / (b - a)
        kam = Kam(0, 400, lp(-2300, -1900, yum(u)), hz=1000)
        peron(c, t, kam, 'gece', 1, dict(goz='acik', bak=(0, .9), agiz='duz'), atki_z=-2250, faz=-.15, kar_n=200)
        vinyet(c, .55)
    else:  # bankın ucunda şefin kasketi ve feneri
        u = t - b
        kam = Kam(lp(40, 190, yum(u / 1.2)), 330, lp(-1250, -820, yum(u / 1.3)), hz=930)

        def on(cc, km):
            with yerde(cc, km, 215, -30):
                with kon(cc, 0, -236, .74, -6):
                    _sapka(cc)
        peron(c, t, kam, 'gece', 1, dict(goz='acik', bak=(.9, .4), agiz='gulumse', bas_a=5), atki_z=-1200, faz=-.15, on=on, kar_n=200, tabela=False)
        vinyet(c, .65)
        buyuk(c, ['KİMİN İÇİN?'], 455, t, k('kimin') - .05, [140], ['#FF7F78'])


def _vagon_ic(c, t):
    """gece treninde pencere kenarında Kerem"""
    c.drawRect(skia.Rect(0, 0, W, H), by('#000', 1, shader=dg(0, 0, 0, H, ['#3A2A2E', '#5C4036', '#3A2622'])))
    ahsap(c, skia.Rect(0, 1240, W, H), '#6B432F', tohum=9)
    k = skia.Rect(90, 380, 640, 1130)
    c.save()
    c.clipRect(k, True)
    c.drawRect(k, by('#000', 1, shader=dg(0, 380, 0, 1130, ['#0D1538', '#22306A', '#4A5A98'])))
    for j, (yy, hh, v, r_) in enumerate(((900, 260, 190, '#26346E'), (980, 170, 420, '#1A2450'))):
        for i in range(12):
            x = (i * 170 - t * v) % 2040 - 300
            c.drawPath(yl(f'M {x:.0f} 1140 L {x+120:.0f} {yy-hh*.4+(i*53)%90:.0f} L {x+240:.0f} 1140 Z'), by(r_))
    r = np.random.default_rng(4)
    for i in range(120):
        x = (r.random() * 900 - t * (700 + 500 * r.random())) % 900
        y = 360 + (r.random() * 800 + t * 160) % 800
        c.drawLine(x, y, x + 26, y - 6, cz('#FFFFFF', 2 + 3 * r.random(), .6))
    c.restore()
    c.drawRect(k, cz('#A87548', 30, uc=False))
    c.drawRect(skia.Rect(60, 1130, 670, 1170), by('#C08A56'))
    isik(c, 800, 420, 900, '#FFC27A', .6)


def s1(c, t, d, k):
    a, b = k('O gece') - .10, k('Trene') - .12
    if t < a:
        _vagon_ic(c, t)
        sal = math.sin(t * 9) * 3
        with kon(c, 720, 2500 + sal, 2.7, .5 * math.sin(t * 4)):
            kerem(c, t, yarim=True, goz='acik', bak=(-.7, .2), agiz='gulumse', kirp=kirpma(t, 1.4))
        _ani(c, .20)
        vinyet(c, .6)
    elif t < b:  # tipide üstümüze gelen tren
        u = (t - a) / (b - a)
        kam = Kam(200, 380, -1400, hz=880)
        fon(c, kam, 'firtina')
        raylar(c, kam, 'firtina', -30)
        z = lp(4200, 500, gir(u, 1.15))
        x = 200
        sx, sy, s = kam(x, 0, z)
        with yerde(c, kam, x, z):
            c.drawRoundRect(skia.Rect(-250, -800, 250, -60), 60, 60, by('#1A2A33'))
            c.drawCircle(0, -470, 215, by('#22363F'))
            c.drawCircle(0, -470, 215, cz('#C9A66B', 16))
            c.drawCircle(0, -470, 150, by('#16242C'))
            c.drawRect(skia.Rect(-60, -940, 60, -760), by('#16242C'))
            c.drawPath(yl('M -250 -130 L 250 -130 L 190 -10 L -190 -10 Z'), by('#8A2A33'))
            c.drawPath(yl('M -240 -800 C -220 -850 220 -850 240 -800 Z'), by('#F4F7FF'))
            c.drawCircle(0, -690, 50, by('#FFF6D8'))
        isik(c, sx, sy - 690 * s, 900 * s + 260, '#FFE3A0', .95)
        isik(c, sx, sy - 690 * s, 300 * s + 60, '#FFFFFF', .8)
        buhar(c, t, sx, sy - 900 * s, 16, 260 * s, .5, '#C9D3EE', 300 * s, 600 * s)
        kar(c, t, 330, 300, 1.9, 1)
        vinyet(c, .7)
    else:  # genç İsmail yeşil fener kaldırıyor
        u = t - b
        q = cik(ar(t, k('hat') - .35, k('hat') + .15))
        kam = Kam(0, 420, lp(-1350, -1180, yum(u / (d - b))), hz=930)
        fon(c, kam, 'firtina')
        with yerde(c, kam, 260, 500):
            istasyon(c, t, 'firtina', .8)
        g = lp(.0, 1, q)
        golge_yer(c, kam, 0, 0, 200)
        with yerde(c, kam, 0, 0):
            sef(c, t, yasli=0, goz='acik', bak=(.6, -.1), agiz='konus' if .0 < math.sin(t * 13) and k('hat') < t < k('diyen') else 'duz', kas_h=.4)
            # kalkan kol + yeşil fener
            a_ = lp(20, -128, q) + 5 * math.sin(t * 3)
            with kon(c, 108, -470, 1, a_):
                c.drawLine(0, 0, 0, 190, cz('#1B2350', 60))
                c.drawLine(0, 0, 0, 190, cz('#2F3A6C', 52))
                c.drawCircle(0, 214, 22, by('#F0C3A0'))
            hx, hy = 108 - math.sin(math.radians(a_)) * 226, -470 + math.cos(math.radians(a_)) * 226
            with kon(c, hx, hy + 4, 1.05, 6 * math.sin(t * 4)):
                fener_ciz(c, 0, t)
                c.drawRect(skia.Rect(-24, 42, 24, 102), by('#6BF0A0', g))
                isik(c, 0, 74, 620, '#4CE88C', .85 * g)
                isik(c, 0, 74, 170, '#D8FFE8', .8 * g)
        kar(c, t, 330, 300, 1.9, 1)
        vinyet(c, .7)
        if t > k('hat') - .1 and t < k('ise') + .25:
            buyuk(c, ['“HAT AÇIK”'], 440, t, k('hat') - .1, [132], ['#8CF5B6'])


def _cig(c, t, u):
    """çığ: yamaçtan inen kar"""
    kam = Kam(0, 420, -1400, hz=1180)
    c.save()
    c.translate(9 * math.sin(t * 47) * cl(u), 7 * math.sin(t * 39) * cl(u))
    fon(c, kam, 'firtina', z=1.55)
    yam = yl('M -100 1400 L -100 620 L 260 380 L 520 560 L 820 300 L 1200 640 L 1200 1400 Z')
    c.drawPath(yam, by('#000', 1, shader=dg(0, 300, 0, 1400, ['#DCE5FF', '#8E9CCB', '#48568C'])))
    r = np.random.default_rng(3)
    for i in range(150):
        f = r.random()
        q = u * 1.25 - f * .35
        if q <= 0:
            continue
        x = 120 + 840 * r.random() + 90 * math.sin(i)
        y = 420 + q * 1250 * (.7 + .5 * r.random())
        s = 40 + 150 * r.random() * min(1.3, q + .3)
        c.drawCircle(x, y, s, by(['#FFFFFF', '#E3EBFF', '#B9C7EE'][i % 3], .60, bulan=s * .22))
    c.restore()


def s2(c, t, d, k):
    a, b = k('İsmail') - .08, k('Zehra') - .10
    if t < a:
        _cig(c, t, t / a)
        kar(c, t, 300, 340, 2.0, 1)
        vinyet(c, .7)
        c.drawRect(skia.Rect(0, 0, W, H), by('#FFFFFF', gir(ar(t, a - .45, a), 2)))
    elif t < b:
        u = t - a
        yuz_yakin(c, t, 'sef', 4.2 + .14 * u, y=H * .47, a=-2, hava='firtina', sicak=.25, kar_n=170, yasli=0, goz='acik' if u < 1.5 else 'kapali', bak=(.1, .9), agiz='uzgun', kas_h=1.5,
                  yas=cl(u / 1.4), bas_y=6)
        c.drawRect(skia.Rect(0, 0, W, H), by('#0A1238', .22))
        c.drawRect(skia.Rect(0, 0, W, H), by('#FFFFFF', 1 - cl(u / .35)))
        vinyet(c, .75)
    else:
        u = (t - b) / (d - b)
        kam = Kam(lp(120, 160, u), 440, lp(-1900, -1650, yum(u)), hz=880)
        fon(c, kam, 'firtina')
        raylar(c, kam, 'firtina', 300)
        isik_yer(c, kam, 330, 100, 520, .7)
        golge_yer(c, kam, 210, 140, 170)
        with yerde(c, kam, 210, 140):
            sal = math.sin(t * 5) * 3
            c.translate(sal, 0)
            sef(c, t, yasli=0, sapka=False, goz='kapali', agiz='uzgun', kas_h=1.6, bas_y=26, bas_a=10)
        with yerde(c, kam, 360, 90):
            fener_ciz_yer(c, t)
        with yerde(c, kam, 440, 60):
            with kon(c, 0, -34, .8, 24):
                _sapka(c)
        golge_yer(c, kam, -170, -680, 170)
        with yerde(c, kam, -170, -680):
            zehra_ayakta_arka(c, t)
        kar(c, t, 300, 160, 1.4, 1)
        vinyet(c, .75)


def fener_ciz_yer(c, t):
    with kon(c, 0, -122, 1):
        fener_ciz(c, .9, t)


def s3(c, t, d, k):
    a, b = k('Hiçbir') - .10, k('örmeye') - .12
    if t < a:
        q = yum(ar(t, .35, 1.6))
        kam = Kam(lp(-60, -20, t / a), 410, lp(-1750, -1560, yum(t / a)), hz=960)
        otur = t > k('banka') + .28

        def arka(cc, km):
            pass

        def on(cc, km):
            if not otur:
                x = lp(-820, 0, yum(ar(t, .0, k('banka') + .25)))
                golge_yer(cc, km, x, -60, 170)
                with yerde(cc, km, x, -60):
                    cc.translate(0, -abs(math.sin(t * 7)) * 8 * (abs(x) > 5))
                    zehra_ayakta(cc, t, 0, omuz_atki=False, goz='acik', bak=(.6, 0), agiz='duz')
            golge_yer(cc, km, 430, 150, 160)
            with yerde(cc, km, 430, 150):
                sef(cc, t, yasli=0, goz='acik', bak=(-.9, .3), agiz='uzgun', kas_h=1.1, bas_a=-4)
        peron(c, t, kam, 'gece', .9, dict(yasli=0, goz='acik', bak=(0, .4), agiz='duz', atki_boy=.35) if otur else None, atki_z=None, on=on, kar_n=180)
        vinyet(c, .6)
    elif t < b:
        u = t - a
        q = yum(ar(t, k('bilmiyormuş') + .1, k('gibi') + .3))
        yuz_yakin(c, t, 'zehra', 4.5 + .13 * u, y=H * .43, hava='gece', yasli=0, goz='acik', bak=(lp(.8, 0, q), lp(-.1, .9, q)), agiz='duz' if q < .5 else 'gulumse', kas_h=lp(1.4, .4, q),
                  yas=.42 * (1 - q), kirp=kirpma(u, 1.5))
        vinyet(c, .65)
    else:
        u = t - b
        eller(c, t, 3.6 + .16 * u, y=-262, yasli=0, hava='gece', orme=1.1, goz='acik', bak=(0, 1), atki_boy=.55)
        vinyet(c, .6)


def s4(c, t, d, k):
    a, b = k('dedi') + .18, k('onun') - .10
    if t < a:  # odada anlatıyor + anı: şefin gülümsemesi
        e = k('onu ayakta') - .1
        if t < e:
            u = t
            yuz_yakin(c, t, 'zehra', 4.3 + .12 * u, y=H * .43, hava='gece', goz='acik', bak=(-.5, .1), agiz='konus' if math.sin(t * 15) > 0 else 'duz', kas_h=.7, kar_n=0)
            isik(c, 60, 1000, 900, '#FFB65C', .5)
            vinyet(c, .6)
        else:
            u = t - e
            kam = Kam(-150, 430, lp(-1180, -1060, u / 1.6), hz=900)

            def on(cc, km):
                isik_yer(cc, km, -170, -60, 460, .6)
                with yerde(cc, km, -345, -60):
                    sef(cc, t, fener=1, goz='acik', bak=(.9, .5), agiz='gulumse', bas_a=5, yasli=.6)
            peron(c, t, kam, 'gece', 1, dict(yasli=.6, goz='acik', bak=(-.9, -.5), agiz='gulumse', bas_a=-4), atki_z=-1100, faz=-.15, on=on, kar_n=120)
            _ani(c, .28)
    elif t < b:
        u = (t - a) / (b - a)
        kam = Kam(0, 400, lp(-1700, -2150, yum(u)), hz=1000)
        n = 3
        i = min(n - 1, int(u * n))
        hv = ('yaz', 'sonbahar', 'kis')[i]
        peron(c, t, kam, hv, .9, dict(yasli=.3 + .35 * i, goz='acik', bak=(-.5, 0), agiz='gulumse'), atki_z=lp(-900, -2100, i / 2), faz=-.15, kar_n=150)
        _parcacik(c, t, hv)
        vinyet(c, .45)
    else:
        u = t - b
        yuz_yakin(c, t, 'zehra', 4.8 + .20 * u, y=H * .55, hava='gece', goz='acik' if t < k('bekledim') + .45 else 'kapali', bak=(0, .05), agiz='gulumse', kas_h=1.1, yas=cl(u / 1.3), kar_n=60)
        isik(c, 60, 1000, 900, '#FFB65C', .4)
        vinyet(c, .65)
        buyuk(c, ['ONUN İÇİN', 'BEKLEDİ'], 425, t, k('onun') - .05, [108, 150], ['#FFFFFF', '#FF7F78'])


def s5(c, t, d, k):
    b = k('“Belki') - .12
    e = k('iki') - .1
    yas_ = cl(t / b)
    # iki yarım ekran: üstte İsmail, altta Zehra; yaşlanıyorlar
    p = cik(ar(t, .0, .5))
    kn = t > b
    for i, (kim, y0, hv) in enumerate((('sef', 0, 'gece'), ('zehra', H / 2, 'kis'))):
        c.save()
        c.clipRect(skia.Rect(0, y0, W, y0 + H / 2), True)
        c.translate(lp((-1) ** (i + 1) * W, 0, p), 0)
        agz = 'konus' if kn and math.sin(t * 13 + i * 2) > .1 and t < k('yarın') + .4 else 'gulumse'
        if kim == 'sef':
            yuz_yakin(c, t, 'sef', 3.55 + .05 * t, y=H * .285, hava=hv, bokeh_t=4, yasli=yas_, goz='acik', bak=(.2, .8), agiz=agz, kas_h=.7, kirp=kirpma(t, 2.2), kar_n=60)
        else:
            yuz_yakin(c, t, 'zehra', 3.7 + .05 * t, y=H * .725, hava=hv, bokeh_t=9, yasli=yas_, goz='acik', bak=(-.2, -.8), agiz=agz, kas_h=.7, kirp=kirpma(t, 2.9, 2.6), kar_n=60)
        c.restore()
    # aradaki çizgi: örülen atkı
    n = lp(80, W + 120, cik(t / max(.1, b)))
    xs = np.linspace(-60, n, 60)
    atki(c, [(x, H / 2 + 12 * math.sin(x / 150 + t)) for x in xs], 74, sutun=7, golge=.6, sacak=n < W)
    vinyet(c, .5, y=.5)
    if kn:
        c.drawRect(skia.Rect(0, 0, W, H), by('#05070F', .16))


SERPME = [(-1, 0)]


def s6(c, t, d, k):
    a, b = k('Sonra') - .12, k('Şimdi') - .10
    if t < a:
        q = yum(ar(t, k('son') - .1, k('ördü') + .2))
        eller(c, t * (1 - .6 * q), 3.6 + .10 * t, y=-262, hava='gece', orme=1 - .7 * q, goz='kapali')
        vinyet(c, .6)
        buyuk(c, ['SON SIRA'], 455, t, k('son') - .1, [140], ['#FFFFFF'])
    elif t < b:  # atkı kırk parçaya bölünüyor
        u = t - a
        c.save()
        kamera(c, 540, 960, 1.06 - .04 * u)
        _masa_ust(c)
        kes = k('kırk') - .1
        n = 9
        for i in range(n):
            t0 = kes + i * .10
            q = cik((t - t0) / .35)
            y = 120 + i * 205
            ac = 26 * q
            x0 = 540 + (40 * math.sin(i * 1.3)) * 1
            pts = [(x0 - 330 + 660 * j / 16 + 0, y + ac * (i - n / 2) * .10 + 14 * math.sin(j * .5 + i)) for j in range(17)]
            atki(c, pts, 124, sutun=9, golge=.5, sacak=q > .3)
            if q < .98 and i < n - 1:
                # henüz kesilmemiş kıvrım: şeridi sonrakine bağlar
                s = 1 if i % 2 == 0 else -1
                x = x0 + 330 * s
                with katman(c, 1 - q):
                    atki(c, [(x + s * 96 * math.sin(math.pi * j / 10), y + 205 * j / 10) for j in range(11)], 124, sutun=9, golge=.3, sacak=False)
        c.restore()
        # makas
        for i in range(8):
            t0 = kes + i * .10
            if t0 - .05 < t < t0 + .10:
                with kon(c, 890 if i % 2 == 0 else 190, 220 + i * 205, 1.5, 90 if i % 2 == 0 else -90):
                    q = abs(math.sin((t - t0 + .05) / .15 * math.pi)) * 22
                    for m in (-1, 1):
                        with kon(c, 0, 0, 1, m * q):
                            c.drawPath(yl('M -6 0 L 0 -150 L 8 0 Z'), by('#DDE3F2'))
                            c.drawCircle(m * 20, 46, 26, cz('#3B3440', 11))
        vinyet(c, .6)
        n_ = int(round(lp(1, 40, cik(ar(t, k('kırk') - .1, k('böldü') + .2), 1.5))))
        if t > k('kırk') - .1:
            c.drawRect(skia.Rect(0, 0, W, H), by('#000', .75 * cl((t - k('kırk') + .1) / .3), shader=rg(540, 880, 700, [('#0B0618', .92), ('#0B0618', .75), ('#0B0618', 0)], [0, .45, 1])))
            yaz(c, str(n_), W / 2, 930, 'siyah', 360, '#FFFFFF', 1, golge=1)
            yaz(c, 'PARÇA', W / 2, 1046, 'siyah', 104, '#FFD08A', 1, golge=1, aralik=6)
    else:  # şafakta kırk çocuk
        u = t - b
        L = d - b
        q = yum(ar(t, k('aynı') - .15, k('aynı') + .55))
        kam = Kam(lp(-160, 120, u / L), lp(430, 380, q), lp(-1750, -1500, u / L), hz=930)
        fon(c, kam, 'safak')
        with yerde(c, kam, 120, 1500):
            istasyon(c, t, 'safak', .6, 8, 15)
        r = np.random.default_rng(14)
        cc_ = []
        mont = ['#E8B04A', '#5B8FC7', '#7FB069', '#B58BD0', '#F08A5D', '#4FA3A5', '#F2C6D0', '#8C9EDB']
        bere = ['#5B7DB8', '#F2E3C6', '#C97B3C', '#4C6B57', '#8E5BA6', '#E8B04A']
        for i in range(40):
            z = 1150 - i * 44 - 30 * r.random() if i < 32 else 60 - (i - 32) * 95
            x0 = (r.random() - .5) * lp(2300, 950, i / 39)
            v = (60 + 90 * r.random()) * (1 if r.random() < .5 else -1)
            cc_.append((z, x0 + v * (u - L / 2), i, 1 if v > 0 else -1, r.random() * 6.28))
        for z, x, i, yon, f in cc_:
            if z < kam.z + 420:
                continue
            golge_yer(c, kam, x, z, 110, .25, '#5A5C9A')
            with yerde(c, kam, x, z):
                c.scale(1.05, 1.05)
                cocuk(c, t, mont[i % 8], sac=['#3B2219', '#6B4026', '#1F1618'][i % 3], kosu=1, faz=f, bere=bere[i % 6], yon=yon, goz='kapali' if i % 3 else 'acik')
        isik(c, 940, 640, 1000, '#FFE3B0', .55)
        kar(c, t, 90, 40, .7, .8)
        vinyet(c, .28, '#6A4A6E')
        if k('kırk', 1) - .1 < t < k('aynı') - .05:
            yaz(c, '40 ÇOCUK', W / 2, 455, 'siyah', 150, '#FFFFFF', cik((t - k('kırk', 1) + .1) / .3), golge=.8)


def s7(c, t, d, k):
    a = k('yarını') - .15
    e = k('ara', 0) + .75
    kam = Kam(0, 380, lp(-1250, -1050, yum(t / d)), hz=900)

    def on(cc, km):
        # yan yana bağlanmış iki atkı parçası + şefin kasketi + örgü şişleri
        with yerde(cc, km, 0, -10):
            with kon(cc, -120, -232, .92, -5):
                _sapka(cc)
            sal = math.sin(t * 1.6) * 8
            for m in (-1, 1):
                pts = [(84 + m * (6 + 46 * (q / 12) ** 1.3) + sal * (q / 12) ** 2 * m, -430 + 250 * q / 12) for q in range(13)]
                atki(cc, pts, 58, sutun=6, golge=.4)
            with kon(cc, 84, -430, 1):
                cc.drawOval(skia.Rect(-46, -28, 46, 30), by('#8A1226'))
                cc.drawOval(skia.Rect(-42, -28, 42, 24), by('#D42A3C'))
                for j in range(-3, 4):
                    cc.drawPath(yl(f'M {j*11} -24 C {j*13} -8 {j*13} 6 {j*11} 20'), cz('#FF8A84', 3, .6))
    peron(c, t, kam, 'safak', .5, None, atki_z=None, on=on, ray=False, lamba_g=0, kar_n=80, kar_h=.7, saat=(17, 40), tabela=False)
    isik(c, 940, 560, 1000, '#FFE3B0', .45)
    vinyet(c, .34, '#4A3058')
    if t < a:
        return
    if t < e:
        c.drawRect(skia.Rect(0, 0, W, 900), by('#000', .55 * cl((t - a) / .3), shader=dg(0, 200, 0, 860, [('#2A1A3E', .85), ('#2A1A3E', 0)])))
        if t < k('Bu') - .1:
            buyuk(c, ['YARINI', 'BEKLEME'], 440, t, a + .05, [110, 160], ['#FFFFFF', '#FFFFFF'])
        else:
            buyuk(c, ['BU AKŞAM', 'ARA'], 440, t, k('Bu') - .08, [110, 200], ['#FFFFFF', '#FF7F78'])
    else:
        u = t - e
        p = yum(u / .5)
        c.drawRect(skia.Rect(0, 0, W, H), by('#1A1230', .66 * p))
        buyuk(c, ['SON'], 800, t, e + .1, [190])
        buyuk(c, ['Seni bekleyen birine gönder'], 900, t, e + .25, [62], ['#FFD08A'], ad='kalin')
        q = cik((u - .5) / .3)
        if q > 0:
            g = gen('Yeni hikâye için takip et', 'sansb', 42) + 96
            with kon(c, W / 2, 1040, .9 + .1 * q):
                c.drawRoundRect(skia.Rect(-g / 2, -56, g / 2, 36), 46, 46, by('#D42A3C', q))
                yaz(c, 'Yeni hikâye için takip et', 0, 5, 'sansb', 42, '#FFFFFF', q)


SAHNELER = [dict(ciz=s0, bas=.05, son=.45), dict(ciz=s1, bas=.20, son=.45, gecis='eri', gs=.4), dict(ciz=s2, bas=.15, son=.50, gecis='siyah', gs=.35),
            dict(ciz=s3, bas=.25, son=.35, gecis='siyah', gs=.6), dict(ciz=s4, bas=.15, son=.60, gecis='eri', gs=.4), dict(ciz=s5, bas=.20, son=.65, gecis='siyah', gs=.4, alt_y=984),
            dict(ciz=s6, bas=.20, son=.50, gecis='siyah', gs=.4), dict(ciz=s7, bas=.20, son=.20, gecis='beyaz', gs=.7)]
KUYRUK = 2.6
MAJOR = (6, 'Şimdi')
YOGUNLUK = [(0, 0, .7), (0, 'Peki', .5), (0, 'kimin', .7), (1, 0, .6), (1, 'O gece', .7), (1, 'Trene', .45), (1, 'Şef', .3), (2, 0, .1), (2, 'İsmail', .5), (2, 'Zehra', .6),
            (3, 0, .45), (3, 'örmeye', .7), (4, 0, .55), (4, 'onu ayakta', .75), (4, 'onun', .9), (5, 0, .8), (5, 'aynı', .5), (5, '“Belki', .15), (5, -.2, .1), (6, 0, .5), (6, 'Sonra', .6),
            (6, 'Şimdi', 1.0), (6, -.1, 1.0), (7, 0, .8), (7, 'Bu', .7), (7, -.1, .9)]
RUZGAR = [(0, 0, .7), (1, 0, .4), (1, 'O gece', 1.6), (2, 0, 2.2), (2, 'İsmail', 1.3), (3, 0, .6), (4, 0, .3), (5, 0, .4), (6, 0, .3), (6, 'Şimdi', .2), (7, 0, .25)]
EFEKT = [(0, 0, 'gum', .8), (0, 'kimin', 'gum', .8), (1, 0, 'cuf', .5), (1, 'O gece', 'duduk', .8), (1, 'hat', 'can', .7), (1, 'Şef', 'gum', 1.0), (2, 0, 'cig', 1.4), (2, 'düşünce', 'gum', 1.2),
         (3, 'örmeye', 'sis', .8), (3, 'örmeye', 'sis', .7, .3), (3, 'örmeye', 'sis', .8, .6), (3, 'örmeye', 'sis', .7, .9), (4, 'onun', 'gum', .7), (5, '“Belki', 'kalp', 1.0), (5, 'yarın', 'kalp', .8, .35),
         (6, .3, 'sis', .8), (6, .7, 'sis', .7), (6, 1.1, 'sis', .8)] + [(6, 'kırk', 'makas', .8, -.1 + .1 * i) for i in range(8)] + [(6, 'Şimdi', 'cocuk', .8), (6, 'çocuk', 'cocuk', .7, .3), (7, 'Bu', 'gum', .6)]
