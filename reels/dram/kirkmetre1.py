"""Kırk Metre, 1. bölüm: Atkı"""
import math

import numpy as np
import skia

from .ortak import *  # noqa: F401,F403
from .kisiler import _sapka, sef_arka
from .ortak import kirpma, bokeh, peron, eller, yuz_yakin, etiket, buyuk, bitis

UZGUN = dict(goz='acik', agiz='uzgun', kas_h=.5)


def s0(c, t, d, k):
    a, b = k('Çünkü') - .10, k('bitirmekten') - .12
    if t < a:  # atkı boyunca yaklaşma
        p = t / a
        kam = Kam(lp(40, 0, p), 380, lp(-2620, -2080, yum(p * .92 + .04)), hz=1085)
        peron(c, t, kam, 'kis', 1, dict(goz='kapali', agiz='uzgun'), atki_z=-2560, faz=-.15)
        vinyet(c, .5)
        buyuk(c, ['BU ATKI', '40 METRE'], 440, t, -1, [92, 186], ['#FFFFFF', '#FF7F78'])
    elif t < b:
        u = t - a
        eller(c, t, 3.75 + .30 * u, y=-266, goz='acik', bak=(0, 1), agiz='uzgun')
        vinyet(c, .55)
    else:
        u = t - b
        q = yum(ar(u, .25, .8))
        yuz_yakin(c, t, 'zehra', 4.5 + .28 * u, y=H * .43, goz='acik', bak=(lp(0, -.8, q), lp(1, -.1, q)), agiz='uzgun', kas_h=lp(.1, .9, q),
                  bas_a=lp(2.5, 0, q), kirp=kirpma(u, 3.0))
        vinyet(c, .6)


def _ani(c, a=.30):
    """anı görünümü: sıcak süzgeç + kenar ışığı"""
    c.drawRect(skia.Rect(0, 0, W, H), by('#FFB870', a * .5, mod=skia.BlendMode.kSoftLight))
    c.drawRect(skia.Rect(0, 0, W, H), by('#000', a, shader=rg(W / 2, H * .45, 1250, [('#FFE9C0', 0), ('#FFE0B0', .05), ('#7A3E1E', .95)], [0, .5, 1])))


def s1(c, t, d, k):
    a, b, e, f = k('bu istasyondan') - .1, k('“Atkım') - .12, k('dedi') + .28, k('Ama')
    if t < a:
        kam = Kam(lp(-90, -40, t / a), 400, lp(-1960, -1760, t / a), hz=1060)

        def on(cc, km):
            golge_yer(cc, km, -330, -30, 170)
            with yerde(cc, km, -345, -30):
                kerem(cc, t, goz='acik', bak=(.9, .4), bas_a=4)
        peron(c, t, kam, 'ani', .55, dict(yasli=0, goz='acik', bak=(-.9, -.6), agiz='gulumse', atki_boy=.30, bas_a=-4), atki_z=None, on=on, ray=False, direk_=False, kar_n=60)
        _ani(c)
        etiket(c, '40 yıl önce', 402, cik((t - .1) / .4), 84, '#FFF3DC')
    elif t < b:
        u = (t - a) / (b - a)
        kam = Kam(lp(30, -10, u), 560, lp(-1330, -1230, u), hz=905)
        fon(c, kam, 'ani')
        with yerde(c, kam, 0, 500):
            vagon(c, 3400, 1, kapi_x=0)
        with yerde(c, kam, 0, 380):
            kerem(c, t, kol=yum((t - a - .15) / .4), goz='acik', bak=(-.3, .3))
        buhar(c, t, 640, 1480, 18, 110, .5, '#FFF6E4', 1100, 300)
        with kon(c, lp(255, 235, u), 2090, 1.5):
            zehra_ayakta_arka(c, t, kol=yum((t - a - .45) / .4))
        _ani(c)
    elif t < e:
        u = t - b
        kn = 'konus' if (math.sin(u * 15) > -.1 and t < k('dedi') - .1) else 'gulumse'
        yuz_yakin(c, t, 'kerem', 4.0 + .16 * u, y=H * .42, a=lp(-2, 1.5, u / 2), hava='ani', kar_n=30, goz='acik', bak=(-.25, .15), agiz=kn, kirp=kirpma(u, 2.2))
        _ani(c, .26)
    else:
        u = t - e
        p = yum(ar(t, f - .15, f + .75))
        z = 700 + 1900 * gir(u / (d - e), 1.6) + 260 * u

        def cek(hava, sicak):
            kam = Kam(lp(330, 360, u / 2), 470, -1450, hz=860)
            fon(c, kam, hava, z=1.05)
            raylar(c, kam, hava, 420)
            with yerde(c, kam, 650, z - 300):
                tren_arka(c)
            buhar(c, t, *kam(650, 500, z - 300)[:2], 14, 300 * kam(0, 0, z - 300)[2], .55, '#FFF3E2' if sicak else '#B9C4E6', 420 * kam(0, 0, z - 300)[2], 520 * kam(0, 0, z - 300)[2])
            with yerde(c, kam, 90, -290):
                zehra_ayakta_arka(c, t, kol=1 - yum(ar(t, f - .4, f + .1)))
                c.save()
                sal = math.sin(t * 2.4) * 14
                atki(c, [(-118 + sal * (i / 14) ** 2, -330 + i * 15) for i in range(15)], 62, sutun=6)
                c.restore()
            if sicak:
                _ani(c)
        cek('ani', True)
        if p > 0:
            with katman(c, p):
                cek('gece', False)
                kar(c, t, 220, 90, 1.25, 1)
                vinyet(c, .55)


MEVSIM = [('ilkbahar', 1), ('yaz', 6), ('sonbahar', 11), ('kis', 17), ('ilkbahar', 23), ('sonbahar', 31), ('kis', 40)]


def _parcacik(c, t, hava):
    if hava == 'ilkbahar':
        ucusan(c, t, 34, lambda cc, i: cc.drawOval(skia.Rect(-13, -8, 13, 8), by(['#F9C6D2', '#FFE3EA', '#F3A9BC'][i % 3], .95)), hiz=130, ruzgar=120)
    elif hava == 'sonbahar':
        ucusan(c, t, 36, lambda cc, i: cc.drawPath(yl('M 0 -20 C 14 -12 14 10 0 20 C -14 10 -14 -12 0 -20 Z'), by(['#E08A3C', '#C9562F', '#F0B94E'][i % 3], .95)), hiz=210, ruzgar=170)
    elif hava == 'yaz':
        ucusan(c, t, 26, lambda cc, i: cc.drawCircle(0, 0, 5, by('#FFF2B8', .8, bulan=2)), hiz=-30, ruzgar=30)


def s2(c, t, d, k):
    a, b = k('Her gün') - .10, k('Çünkü') - .05
    if t < a:
        n = len(MEVSIM)
        u = t / a * n
        i = min(n - 1, int(u))
        hava, yil = MEVSIM[i]
        p = i / (n - 1)
        kam = Kam(0, 400, lp(-2150, -1900, t / a), hz=1010)
        peron(c, t, kam, hava, .35 if hava in ('ilkbahar', 'yaz') else 1, dict(yasli=lp(.05, 1, p), goz='acik', bak=(.9, -.1), agiz='duz'),
              atki_z=lp(-150, -1980, p ** .8), faz=-.15, lamba_g=0 if hava in ('ilkbahar', 'yaz') else 1, kar_n=150)
        _parcacik(c, t, hava)
        vinyet(c, .42)
        c.drawRect(skia.Rect(0, 0, W, H), by('#FFFFFF', .30 * (1 - cl((u - i) / .22))))
        s = 1 + .10 * (1 - cl((u - i) / .3))
        with kon(c, W / 2, 470, s):
            yaz(c, f'{yil}. YIL', 0, 0, 'siyah', 130, '#FFFFFF', 1, golge=1)
    elif t < b:
        u = t - a
        eller(c, t * 1.05, 3.7 + .14 * u, y=-262, orme=1.2, goz='acik', bak=(0, 1))
        vinyet(c, .55)
        buyuk(c, ['1 GÜN', '1 SIRA'], 440, t, k('tek') - .15, [84, 128], ['#FFE2B0', '#FFFFFF'])
    else:
        u = (t - b) / (d - b)
        son = ar(t, k('umut') - .1, k('bitecek') + .35)
        titre = 1 if son < .02 else cl(1 - son + .45 * math.sin(t * 31) * math.sin(t * 13) * (1 - son))
        kam = Kam(lp(0, -30, u), 430, lp(-1750, -2700, yum(u)), hz=1010)
        peron(c, t, kam, 'gece', lp(1, .12, yum(son)), dict(goz='acik', bak=(0, .9), agiz='uzgun', kas_h=.6), atki_z=-2650, faz=-.15, lamba_g=titre, kar_n=210, kar_h=1.15, ruz=80)
        vinyet(c, lp(.5, .95, son))


def s3(c, t, d, k):
    a, b = k('“Belki') - .12, k('Belki yarın.', 1) - .14 if False else k('Belki', 1) - .14
    if t < a:
        q = cik(t / 1.7, 2)
        x = lp(-1050, -350, q)
        adim = math.sin(t * 9) * (1 - q) * 10
        kam = Kam(-70, 420, lp(-1500, -1360, yum(t / a)), hz=930)

        def on(cc, km):
            golge_yer(cc, km, x, -60, 180)
            isik_yer(cc, km, x + 180, -60, 460, .55)
            with yerde(cc, km, x, -60):
                cc.translate(0, -abs(adim))
                sef(cc, t, fener=1, goz='acik', bak=(.9, .5), agiz='duz', bas_a=lp(0, 5, q))
        peron(c, t, kam, 'gece', 1, dict(goz='acik', bak=(lp(0, -.9, yum((t - .9) / .5)), lp(1, -.5, yum((t - .9) / .5))), agiz='duz', bas_a=lp(0, -4, yum((t - .9) / .5))),
              atki_z=-1400, faz=-.15, on=on)
        vinyet(c, .5)
    elif t < b:
        u = t - a
        kn = 'konus' if math.sin(u * 14) > 0 and t < k('Abla') + .35 else 'gulumse'
        yuz_yakin(c, t, 'sef', 4.1 + .16 * u, y=H * .47, a=2, hava='gece', fener=0, goz='acik', bak=(.6, .55), agiz=kn, kas_h=.8, kirp=kirpma(u, 1.6))
        isik(c, 900, 1500, 900, '#FFB65C', .35)
        vinyet(c, .55)
    else:
        u = t - b
        yuz_yakin(c, t, 'zehra', 4.3 + .2 * u, y=H * .43, hava='gece', goz='acik' if u < .55 else 'kapali', bak=(-.7, -.35), agiz='gulumse', kas_h=.7, bas_a=-2)
        isik(c, 60, 1300, 900, '#FFB65C', .35)
        vinyet(c, .55)


def s4(c, t, d, k):
    a, b = k('Ve o') - .12, k('kırk yılda') - .1
    sn = k('öldü') + .05
    if t < a:
        g = 1 if t < sn else max(0, 1 - (t - sn) / .28)
        g *= 1 if t > sn else (.85 + .15 * math.sin(t * 17) * math.sin(t * 7))
        kam = Kam(0, 210, lp(-900, -780, t / a), hz=800)
        fon(c, kam, 'gece')
        with yerde(c, kam, 0, 420):
            istasyon(c, t, 'gece', .10)
        c.drawRect(skia.Rect(0, 0, W, H), by('#060A20', .30))
        isik_yer(c, kam, 0, 0, 700, .75 * g)
        golge_yer(c, kam, 0, 0, 150, .5)
        with yerde(c, kam, -4, 0):
            with kon(c, 0, -300, 2.45):
                fener_ciz(c, max(g, 0), t)
            with kon(c, 6, -214, 1.7, -7):
                _sapka(c)
            c.drawPath(yl('M -96 -324 C -70 -352 40 -356 92 -330 C 70 -318 -60 -314 -96 -324 Z'), by('#F4F7FF', .0))
        if t > sn:
            u = t - sn
            for i in range(10):
                q = cl(u / 1.4 - i * .05)
                if 0 < q < 1:
                    c.drawCircle(540 + 40 * math.sin(i + u * 3) * q, 1010 - 480 * q, 16 + 60 * q, by('#C9D2EE', .30 * (1 - q), bulan=14))
        kar(c, t, 210, 60, 1.0)
        vinyet(c, lp(.6, .95, 1 - g))
    elif t < b:
        u = (t - a) / (b - a)
        kam = Kam(0, 410, lp(-1750, -1500, yum(u)), hz=960)

        def on(cc, km):
            with yerde(cc, km, 300, -120):
                for q in (-14, 12):
                    cc.drawLine(-80, 6 + q, 90, -6 - q, cz('#D9C6A8', 7))
        peron(c, t, kam, 'gece', .55, dict(goz='kapali', agiz='uzgun', el_bos=True, bas_y=8), atki_z=-1650, faz=-.15, lamba_g=.6, on=on, kar_n=230)
        vinyet(c, .7)
    else:
        u = t - b
        yuz_yakin(c, t, 'zehra', 4.4 + .20 * u, y=H * .43, hava='gece', sicak=.45, kar_n=90, goz='acik', bak=(.1, .7), agiz='uzgun', kas_h=1.1,
                  yas=ar(t, k('ilk') - .1, d), kirp=kirpma(u, 1.9))
        c.drawRect(skia.Rect(0, 0, W, H), by('#0A1238', .22))
        vinyet(c, .72)


def cekmece(c, t, ac=0.0, sars=0.0, g=1.0, icerik=None):
    """masadaki çekmece, önden yakın. ac: 0 kapalı → 1 açık"""
    ahsap(c, skia.Rect(-100, -100, 1200, 2050), '#4E3024', tohum=8)
    c.drawRect(skia.Rect(-100, 380, 1200, 440), by('#8A5A38'))
    c.drawRect(skia.Rect(-100, 440, 1200, 530), by('#000', .85, shader=dg(0, 440, 0, 530, [('#0E0612', .9), ('#0E0612', 0)])))
    bosluk = skia.Rect(110, 640, 970, 1160)
    c.drawRoundRect(bosluk, 10, 10, by('#120812'))
    y = 460 * yum(ac)
    if ac > 0:
        c.save()
        c.clipRect(skia.Rect(110, 640, 970, 660 + y + 40), True)
        c.drawRect(skia.Rect(110, 640, 970, 1700), by('#3A2119'))
        isik(c, 540, 900, 640, '#FFC673', .75 * ac * g)
        if icerik:
            icerik(c)
        c.restore()
    dx = sars * 9 * math.sin(t * 58)
    with kon(c, dx, y, 1):
        r = skia.Rect(96, 626, 984, 1174)
        c.drawRect(skia.Rect(96, 1160, 984, 1230), by('#0A0410', .5, bulan=20))
        ahsap(c, r, '#7A4B32', tohum=5)
        c.drawRect(r, cz('#2A1512', 9, uc=False))
        c.drawRoundRect(skia.Rect(150, 680, 930, 1120), 14, 14, cz('#2A1512', 6, .75))
        c.drawRoundRect(skia.Rect(156, 688, 936, 1128), 14, 14, cz('#D79A66', 3, .30))
        c.drawRect(r, by('#000', .75, shader=rg(760, 600, 900, [('#FFC27A', .55), ('#FFC27A', .10), ('#12061A', .75)], [0, .45, 1])))
        # kilit aynası
        c.drawPath(yl('M 540 756 C 610 756 632 806 622 872 C 616 930 580 978 540 1000 C 500 978 464 930 458 872 C 448 806 470 756 540 756 Z'), by('#1A0C10', .6, bulan=8))
        c.drawPath(yl('M 540 748 C 610 748 632 798 622 864 C 616 922 580 970 540 992 C 500 970 464 922 458 864 C 448 798 470 748 540 748 Z'), by('#000', 1, shader=dg(460, 750, 630, 980, ['#F3D58A', '#C39443', '#7A5520'])))
        for x, yy in ((540, 776), (488, 858), (592, 858), (540, 966)):
            c.drawCircle(x, yy, 9, by('#6E4B1C'))
        c.drawCircle(540, 850, 21, by('#140A10'))
        c.drawPath(yl('M 531 856 L 549 856 L 558 916 L 522 916 Z'), by('#140A10'))


def s5(c, t, d, k):
    a, b = k('kilitli') - .15, k('İçinden') - .10
    ac0 = b - .42
    if t < a:
        u = t / a
        c.save()
        kamera(c, 540, lp(960, 1010, yum(u)), lp(1.0, 1.10, yum(u)))
        oda(c, t, 1, sapka=True)
        with kon(c, lp(500, 520, u), 1705, 1.18):
            sef(c, t, genc=True, yasli=0, goz='acik', bak=(lp(-.8, .1, yum((t - .5) / .6)), lp(-.2, 1, yum((t - .5) / .6))), agiz='duz', kirp=kirpma(t, 2.4),
                bas_y=lp(0, 8, yum((t - .5) / .6)))
        masa(c)
        with kon(c, 845, 1262, 1.05):
            lamba(c, 1, t)
        with kon(c, 215, 1262):
            for i, r_ in enumerate(('#3E5A7A', '#7A3B46', '#C9A66B')):
                c.drawRoundRect(skia.Rect(-118 + 6 * i, -36 - 36 * i, 112 - 9 * i, -2 - 36 * i), 5, 5, by(r_))
                c.drawRect(skia.Rect(-108 + 6 * i, -30 - 36 * i, 104 - 9 * i, -8 - 36 * i), by('#F1E4C8', .25))
        c.restore()
        vinyet(c, .6)
    elif t < b:
        sars = 1 if (.35 < t - a < .60 or .80 < t - a < 1.05) else 0
        ac = .10 * ar(t, ac0, b)
        c.save()
        kamera(c, 540, 900, 1 + .10 * (t - a))
        cekmece(c, t, ac, sars)
        c.restore()
        vinyet(c, .7)
    else:
        u = t - b
        r = np.random.default_rng(9)

        def ic(cc):
            for i in range(9):
                with kon(cc, 300 + i % 3 * 240 + r.integers(-20, 20), 760 + i // 3 * 120, .95, float(r.integers(-9, 9))):
                    zarf(cc, 400, 250)
        c.save()
        kamera(c, 540, 880, 1.10)
        cekmece(c, t, lp(.10, 1, cik(u / .35)), 0, 1, ic)
        c.restore()
        c.drawRect(skia.Rect(0, 0, W, H), by('#0B0618', .35 * cl(u / .5)))
        r = np.random.default_rng(21)
        for i in range(40):
            t0 = .10 + i * .030
            q = cl((u - t0) / 1.25)
            if q <= 0:
                continue
            hx, hy = 540 + (r.random() - .5) * 1350, 250 + r.random() * 1500
            e_ = cik(q, 2.4)
            x, y = lp(540, hx, e_), lp(1000, hy, e_) - 150 * math.sin(math.pi * e_)
            s = lp(.25, .62 + .55 * r.random(), e_)
            with kon(c, x, y + 12 * math.sin(t * 2 + i), s, lp(0, (r.random() - .5) * 80, e_) + 4 * math.sin(t * 1.7 + i)):
                zarf(c, 400, 250, eski=.2 + .7 * r.random())
        vinyet(c, .55)
        c.drawRect(skia.Rect(0, 0, W, H), by('#000', .78 * cl((t - k('tam') + .1) / .3), shader=rg(540, 880, 760, [('#0B0618', .95), ('#0B0618', .8), ('#0B0618', 0)], [0, .45, 1])))
        n = int(round(lp(1, 40, cik(ar(t, k('tam') - .1, k('kırk') + .25), 2))))
        if t > k('tam') - .1:
            with kon(c, W / 2, 930, 1 + .12 * (1 - cl((t - k('kırk')) / .3)) * (t > k('kırk'))):
                yaz(c, str(n), 0, 0, 'siyah', 380, '#FFFFFF', 1, golge=1)
                yaz(c, 'MEKTUP', 0, 116, 'siyah', 104, '#FFD08A', 1, golge=1, aralik=6)


def s6(c, t, d, k):
    a = k('Ve hepsinin') - .10
    im = k('Kerem') - .05
    if t < a:
        u = t / a
        c.save()
        kamera(c, 540, 960, lp(1.02, 1.12, u), lp(-1.5, 1.5, u))
        ahsap(c, skia.Rect(-200, -200, 1300, 2200), '#5E3A2A', 'dikey', 14)
        isik(c, 860, 560, 1100, '#FFB65C', .55)
        r = np.random.default_rng(3)
        yer = [(300, 520, -9), (770, 640, 7), (330, 930, 6), (800, 1040, -8), (420, 1330, -4), (560, 830, 3)]
        for i, (x, y, an) in enumerate(yer):
            q = cik((t - .02 - i * .20) / .28)
            if q <= 0:
                continue
            with kon(c, x, lp(y - 160, y, q), lp(1.7, 1.22 if i < 5 else 1.5, q), lp(an + 14, an, q)):
                zarf(c, 430, 275, ust=('Anneme', 'Kardelen İstasyonu'), eski=.25 + .12 * i)
        c.restore()
        vinyet(c, .6)
    else:
        u = t - a
        p = yum(ar(t, a, im - .2))
        z = lp(1.0, 1.55, p) + .10 * cik((t - im) / .5) + .03 * max(0, t - im)
        c.save()
        kamera(c, lp(540, 600, p), lp(700, 1330, p), z, lp(-3, -1.5, p))
        ahsap(c, skia.Rect(-400, -400, 1500, 2600), '#5E3A2A', 'dikey', 14)
        isik(c, 900, 900, 1200, '#FFB65C', .5)
        with kon(c, 110, 170, 1):
            kagit_sayfa(c, 860, 1360, satir=92, ust=236)
            r = np.random.default_rng(5)
            for i in range(9):
                y = 226 + i * 92
                x = 120 + (60 if i == 0 else 0)
                q = skia.Path()
                q.moveTo(x, y - 10)
                son = 250 if i == 0 else 760 - (330 if i == 8 else 60 * r.random())
                while x < son:
                    w = 13 + 12 * r.random()
                    q.cubicTo(x + w * .3, y - 34 - 18 * r.random(), x + w * .7, y + 6, x + w, y - 10 - 8 * r.random())
                    x += w
                    if r.random() < .16:
                        x += 22
                        q.moveTo(x, y - 12)
                c.drawPath(q, cz('#2B2A5C', 4, .72))
            el_yazi(c, 'Oğlun,', 470, 1120, 84, 1)
            el_yazi(c, 'Kerem', 470, 1250, 170, (t - im) / .60)
        c.restore()
        vinyet(c, lp(.55, .85, yum((t - im) / .4)))


def s7(c, t, d, k):
    a = k('Devamı') - .15

    def dis(cc, p=0.0):
        kam = Kam(0, 420, lp(-1900, -1250, p), hz=lp(860, 930, p))
        peron(cc, t, kam, 'gece', .8, dict(goz='kapali', agiz='uzgun', el_bos=True), atki_z=-1800, faz=-.15, lamba_g=.9, kar_n=170)
    if t < a:
        u = t / a
        c.save()
        c.translate(540, 905)
        c.scale(.88, .88)
        c.translate(-540, -960)
        dis(c)
        c.restore()
        # pencere çerçevesi
        for r in (skia.Rect(-50, -50, 90, 1980), skia.Rect(990, -50, 1130, 1980), skia.Rect(-50, 1390, 1130, 1980), skia.Rect(-50, -50, 1130, 330)):
            c.drawRect(r, by('#3A2A3E'))
        for r in (skia.Rect(60, 300, 1020, 336), skia.Rect(60, 1384, 1020, 1424), skia.Rect(62, 300, 96, 1424), skia.Rect(984, 300, 1018, 1424), skia.Rect(236, 330, 258, 1390),
                  skia.Rect(822, 330, 844, 1390), skia.Rect(90, 560, 990, 580)):
            c.drawRect(r, by('#7A5138'))
            c.drawRect(skia.Rect(r.left(), r.top(), r.right(), r.top() + 5), by('#FFD9A0', .30))
        c.drawPath(yl('M 96 1386 C 130 1340 200 1356 236 1346 L 236 1386 Z M 258 1386 C 300 1346 700 1372 822 1350 L 822 1386 Z M 844 1386 C 900 1356 950 1366 984 1326 L 984 1386 Z'), by('#DCE6FF', .9))
        isik(c, 1060, 1500, 900, '#FFB25A', .40)
        with kon(c, lp(292, 312, u), 1560, 2.35):
            sef_arka(c, t, bas_a=lp(4, 7, u))
        with kon(c, lp(800, 780, u), 1660, 1.15, -10 + 2 * math.sin(t * 2)):
            zarf(c, 430, 275)
        vinyet(c, .55)
        buyuk(c, ['NEDEN', 'SAKLADI?'], 470, t, k('neden') - .1, [120, 170], ['#FFFFFF', '#FF7F78'])
    else:
        u = t - a
        dis(c, .35 + .10 * u)
        bitis(c, u, '2. BÖLÜM', 'Yarın 18:00’de', 'Takip et, kaçırma')
        vinyet(c, .5)


SAHNELER = [dict(ciz=s0, bas=.05, son=.35), dict(ciz=s1, bas=.22, son=.55, gecis='beyaz', gs=.42), dict(ciz=s2, bas=.12, son=.55, gecis='eri', gs=.30),
            dict(ciz=s3, bas=.30, son=.40, gecis='eri', gs=.45), dict(ciz=s4, bas=.45, son=.75, gecis='siyah', gs=.8),
            dict(ciz=s5, bas=.25, son=.45, gecis='siyah', gs=.5), dict(ciz=s6, bas=.10, son=.85), dict(ciz=s7, bas=.15, son=.20, gecis='siyah', gs=.4)]
KUYRUK = 1.5
YOGUNLUK = [(0, 0, .75), (0, 'Çünkü', .5), (1, 0, .45), (1, '“Atkım', .6), (1, 'dönmedi', .75), (2, 0, .85), (2, 'Her gün', .55), (2, 'umut', .5), (3, 0, .5),
            (3, 'Belki', .55), (4, 0, .35), (4, 'öldü', .0), (4, 'Ve o', .0), (4, 'kırk yılda', .55), (4, 'örmedi', .6), (5, 0, .30), (5, 'kilitli', .30), (5, 'İçinden', .85),
            (6, 0, .6), (6, 'aynı isim', .25), (6, 'Kerem', .0), (6, -.2, .05), (7, 0, .6), (7, 'Devamı', .95), (7, -.1, .8)]
RUZGAR = [(0, 0, .8), (1, 0, .25), (1, 'Ama', .5), (2, 0, .5), (2, 'umut', 1.2), (3, 0, .6), (4, 0, 1.0), (4, 'öldü', 1.6), (5, 0, .25), (6, 0, .15), (7, 0, .7)]
EFEKT = [(0, 0, 'gum', .8), (0, 'Çünkü', 'sis', .8), (0, 'Çünkü', 'sis', .7, .32), (0, 'Çünkü', 'sis', .8, .62), (0, 'Çünkü', 'sis', .6, .95), (0, 'Çünkü', 'sis', .7, 1.25),
         (1, 0, 'can', .5), (1, 'bu istasyondan', 'duduk', .8), (1, 'dedi', 'cuf', 1.0), (2, 'Her gün', 'sis', .8), (2, 'Her gün', 'sis', .7, .35), (2, 'Her gün', 'sis', .8, .7),
         (2, 'Her gün', 'sis', .7, 1.05), (2, 'Her gün', 'sis', .8, 1.4), (2, 'Her gün', 'sis', .7, 1.75), (4, 'öldü', 'ufle', 1.0), (4, 'öldü', 'gum', 1.1, .12),
         (5, 0.0, 'tik', .6), (5, 1.0, 'tik', .6), (5, 'kilitli', 'kilit', .7, .22), (5, 'kilitli', 'kilit', .8, .66), (5, 'İçinden', 'kilit', 1.0, -.5), (5, 'İçinden', 'cekmece', 1.0, -.15),
         (5, 'tam', 'kagit', .8), (5, 'kırk', 'gum', .8), (5, 'mektup', 'kagit', .8), (6, .02, 'kagit', .7), (6, .22, 'kagit', .6), (6, .42, 'kagit', .7), (6, .62, 'kagit', .6),
         (6, .82, 'kagit', .7), (6, 1.02, 'kagit', .6), (6, 'altında', 'kalp', .8), (6, 'isim', 'kalp', 1.0), (6, 'Kerem', 'gum', 1.4), (7, 'sakladı', 'gum', .8), (7, 'Devamı', 'ters', .9, -.9)]
