"""Kırk Metre, 2. bölüm: Mektuplar"""
import math

import numpy as np
import skia

from .ortak import *  # noqa: F401,F403
from .kirkmetre1 import _ani, _parcacik, cekmece
from .kisiler import _sapka, sef_arka, zehra_ayakta
from .ortak import kirpma, bokeh, peron, eller, yuz_yakin, etiket, buyuk, bitis


def _masa_ust(c, x=0, y=0):
    ahsap(c, skia.Rect(-500, -500, 1600, 2500), '#5E3A2A', 'dikey', 14)
    isik(c, 880, 620, 1200, '#FFB65C', .52)


def _cizgi_yazi(c, x0, y0, x1, satir, adim, tohum=5, renk='#2B2A5C', kal=4, a=.72, kisa=.0):
    r = np.random.default_rng(tohum)
    for i in range(satir):
        y, x = y0 + i * adim, x0
        son = x1 - (x1 - x0) * (.05 + .22 * r.random()) - ((x1 - x0) * .4 if i == satir - 1 else 0)
        q = skia.Path()
        q.moveTo(x, y - 10)
        while x < son:
            w = 13 + 12 * r.random()
            q.cubicTo(x + w * .3, y - 34 - 14 * r.random(), x + w * .7, y + 6, x + w, y - 10 - 8 * r.random())
            x += w
            if r.random() < .17:
                x += 20
                q.moveTo(x, y - 12)
        c.drawPath(q, cz(renk, kal, a))


def foto(c, w=420, h=540, t=0.0):
    """Kerem'in çerçeveli eski fotoğrafı; (0,0) orta"""
    c.drawRect(skia.Rect(-w / 2 + 6, -h / 2 + 12, w / 2 + 12, h / 2 + 20), by('#0A0618', .55, bulan=16))
    c.drawRect(skia.Rect(-w / 2, -h / 2, w / 2, h / 2), by('#F4EAD6'))
    ic = skia.Rect(-w / 2 + 26, -h / 2 + 26, w / 2 - 26, h / 2 - 84)
    c.save()
    c.clipRect(ic, True)
    c.drawRect(ic, by('#000', 1, shader=rg(0, -80, 420, ['#E8D3AE', '#B08E68', '#6E523C'])))
    with kon(c, 0, 612, 1.12):
        kerem(c, 0, yarim=True, goz='acik', bak=(0, 0))
    c.drawRect(ic, by('#A5733F', .42, mod=skia.BlendMode.kMultiply))
    c.drawRect(ic, by('#000', .5, shader=rg(0, -40, 330, [('#3A2010', 0), ('#3A2010', .1), ('#3A2010', .8)], [0, .6, 1])))
    c.restore()
    yaz(c, 'Kerem', 0, h / 2 - 28, 'el', 58, '#4A3A5C')


def s0(c, t, d, k):
    a, b = k('Hepsi') - .05, k('Ve annesinin') - .1
    if t < a:
        c.save()
        kamera(c, 540, 960, 1.18 - .12 * yum(t / a), lp(-4, 0, yum(t / a)))
        _masa_ust(c)
        r = np.random.default_rng(31)
        for i in range(26):
            x, y = 540 + (r.random() - .5) * 1150, 960 + (r.random() - .5) * 1500
            with kon(c, x, y, .95 + .25 * r.random(), (r.random() - .5) * 70):
                zarf(c, 420, 265, eski=.2 + .7 * r.random())
        with kon(c, 540, 1060, 1.55 + .03 * math.sin(t * 2), -5):
            zarf(c, 460, 290, eski=.2)
        c.restore()
        c.drawRect(skia.Rect(0, 0, W, 900), by('#000', .92, shader=dg(0, 250, 0, 860, [('#0B0618', .95), ('#0B0618', .80), ('#0B0618', 0)], [0, .55, 1])))
        vinyet(c, .55)
        buyuk(c, ['40 MEKTUP', 'HİÇ VERİLMEDİ'], 480, t, -1, [160, 104], ['#FFFFFF', '#FF7F78'])
    elif t < b:
        u = t - a
        c.save()
        kamera(c, 540, 900, 1.04 + .07 * u, 1.5 * u - 2)
        _masa_ust(c)
        r = np.random.default_rng(8)
        for i in range(12):
            with kon(c, 540 + (r.random() - .5) * 1250, 960 + (r.random() - .5) * 1650, 1.05, (r.random() - .5) * 60):
                zarf(c, 420, 265, eski=.2 + .7 * r.random())
        with kon(c, 540, 860, 1.62, -4):
            foto(c, t=t)
        c.restore()
        vinyet(c, .7)
    else:
        u = (t - b) / (d - b)
        kam = Kam(lp(60, 0, u), 400, lp(-1500, -2150, yum(u)), hz=1000)
        peron(c, t, kam, 'gece', .75, dict(goz='acik', bak=(.8, 0), agiz='duz', el_bos=True), atki_z=-2100, faz=-.15, kar_n=200)
        vinyet(c, .6)


def s1(c, t, d, k):
    a, e = k('“Anne') - .15, k('Geliyorum') - .12
    if t < a:
        u = t
        yuz_yakin(c, t, 'genc', 3.5 + .10 * u, y=H * .42, hava='gece', kar_n=0, goz='acik', bak=(0, .9), agiz='duz', kas_h=.6, kirp=kirpma(u, 1.2))
        isik(c, 1000, 900, 900, '#FFB65C', .45)
        with kon(c, lp(330, 300, u / 2), lp(1660, 1590, cik(u / .8)), 1.7, -7):
            zarf(c, 430, 275)
        vinyet(c, .6)
    elif t < e:
        u = t - a
        c.save()
        kamera(c, 540, lp(870, 960, yum(u / (e - a))), 1.02 + .02 * u, -2 + .4 * u)
        _masa_ust(c)
        with kon(c, 90, 250, 1):
            kagit_sayfa(c, 900, 1420, satir=150, ust=250)
            sat = [('Anne,', 'Anne'), ('burada çok kar var', 'burada'), ('ama ben iyiyim.', 'ama'), ('Atkımı sakın', 'Atkımı'), ('bitirme.', 'bitirme')]
            for i, (m, kl) in enumerate(sat):
                t0 = k(kl) - .12
                el_yazi(c, m, 120, 232 + i * 150, 108, (t - t0) / (.16 + .045 * len(m)))
        c.restore()
        vinyet(c, .55)
    else:
        u = t - e
        kam = Kam(0, 380, -1500, hz=900)
        fon(c, kam, 'ani')
        z = lp(-250, -760, cik(u / (d - e + .5), 1.5))
        isik(c, 540, 760, 900, '#FFF0C8', .5)
        golge_yer(c, kam, 0, z, 180)
        with yerde(c, kam, 0, z):
            c.translate(0, -abs(math.sin(t * 7)) * 12)
            kerem(c, t, goz='acik', bak=(0, 0), kol=yum((u - .5) / .4))
        kar(c, t, 200, 50, 1)
        _ani(c, .45)


def s2(c, t, d, k):
    a, b = k('Ama') - .08, k('Hiçbirinde') - .12
    if t < a:  # kayan zarf şeridi
        _masa_ust(c)
        x = lp(0, -3700, yum(t / a) * .85 + t / a * .15)
        for i in range(14):
            xx = 260 + i * 400 + x
            if -400 < xx < 1500:
                y = 900 + (90 if i % 2 else -70)
                with kon(c, xx, y, 1.02, -6 if i % 2 else 5):
                    zarf(c, 450, 290, eski=.95 - i * .06)
                yaz(c, f'{[1, 2, 3, 5, 8, 11, 15, 19, 23, 27, 31, 35, 38, 40][i]}. kış', xx, y + (250 if i % 2 else -210), 'egik', 62, '#FFE2B0', 1, golge=1)
        vinyet(c, .6)
    elif t < b:
        u = t - a
        q = yum(ar(t, k('tuhaflık') - .1, k('tuhaflık') + .25))
        yuz_yakin(c, t, 'genc', lp(3.6, 4.7, q) + .1 * u, y=H * .43, a=lp(0, -3, q), hava='gece', kar_n=0, goz='acik', bak=(lp(-.8, .7, yum(u / .9)), .7), agiz='duz', kas_h=lp(0, 1.1, q))
        isik(c, 1000, 900, 900, '#FFB65C', .45)
        vinyet(c, .65)
    else:
        u = t - b
        q = yum(ar(u, .15, .75))
        c.save()
        kamera(c, lp(540, 700, q), lp(960, 850, q), lp(1.0, 1.75, q) + .03 * u, lp(-4, -2, q))
        _masa_ust(c)
        with kon(c, 540, 950, 1.95, -3):
            zarf(c, 460, 300, pul='bos', eski=.4)
        c.restore()
        vinyet(c, .6)
        buyuk(c, ['PUL YOK'], 455, t, k('pul') - .1, [150], ['#FF7F78'])


def _defter(c):
    """istasyon defteri: (0,0) sol üst, 860x1180"""
    c.drawRoundRect(skia.Rect(-26, -20, 886, 1210), 14, 14, by('#0A0618', .55, bulan=18))
    c.drawRoundRect(skia.Rect(-26, -26, 886, 1200), 14, 14, by('#5C2A2E'))
    c.drawRect(skia.Rect(0, 0, 860, 1176), by('#EFE0BE'))
    kagit(c, skia.Rect(0, 0, 860, 1176), .3, 1.6, 2)
    for y in range(200, 1160, 88):
        c.drawLine(30, y, 830, y, cz('#5E7A6E', 1.8, .5))
    for x in (190, 560):
        c.drawLine(x, 120, x, 1150, cz('#A0502E', 2, .45))
    yaz(c, 'İSTASYON DEFTERİ', 430, 84, 'daktilo', 52, '#4A3324')


def _kelime(c, x, y, s, isikli=0.0):
    """karşılaştırılan söz: 'kar var'"""
    with kon(c, x, y, s):
        g = gen('çok kar var', 'el', 120)
        if isikli:
            c.drawRoundRect(skia.Rect(-g / 2 - 24, -96, g / 2 + 24, 40), 26, 26, by('#FFD070', .55 * isikli, bulan=14))
        yaz(c, 'çok kar var', 0, 0, 'el', 120, '#2B2A5C')


def s3(c, t, d, k):
    a, b = k('Ve donup') - .10, k('El') - .12
    if t < a:
        u = t / a
        c.save()
        kamera(c, 540, 960, 1.0 + .06 * u, 1.5 * u)
        _masa_ust(c)
        with kon(c, 60, 640, .92, -3):
            _defter(c)
            for i, (s, v, n) in enumerate((('17:40', 'çok kar var', 'İsmail'), ('18:05', 'yol temiz', 'İsmail'), ('17:40', 'hat açık', 'İsmail'), ('21:10', 'çok kar var', 'İsmail'), ('17:40', 'gecikme yok', 'İsmail'))):
                y = 188 + i * 176
                yaz(c, s, 100, y, 'el', 66, '#3B3A6C')
                yaz(c, v, 372, y, 'el', 72, '#3B3A6C')
                yaz(c, n, 700, y, 'el', 72, '#3B3A6C')
        q = cik(ar(t, k('yanına') - .5, k('koydu') + .15))
        with kon(c, lp(900, 250, q), lp(-760, 330, q), .80, lp(24, 5, q)):
            kagit_sayfa(c, 860, 900, satir=150, ust=250)
            yaz(c, 'Anne,', 130, 232, 'el', 110, '#2B2A5C', hiza='sol')
            yaz(c, 'burada çok kar var', 130, 382, 'el', 110, '#2B2A5C', hiza='sol')
            yaz(c, 'ama ben iyiyim.', 130, 532, 'el', 110, '#2B2A5C', hiza='sol')
        c.restore()
        vinyet(c, .55)
    elif t < b:
        u = t - a
        q = cik((t - k('kaldı') + .15) / .18)
        yuz_yakin(c, t, 'genc', lp(3.7, 4.9, q) + .05 * u, y=H * .43, hava='gece', kar_n=0, goz='acik', bak=(0, lp(.9, .1, q)), agiz='konus' if q > .5 else 'duz', kas_h=lp(.4, 1.8, q))
        isik(c, 1000, 900, 900, '#FFB65C', .45)
        vinyet(c, .7)
    else:
        u = t - b
        q = yum(ar(t, k('yazısı') - .2, k('aynıydı') + .05))
        p = yum(ar(t, k('aynıydı') + .02, k('aynıydı') + .3))
        c.drawRect(skia.Rect(0, 0, W, H), by('#EFE0BE'))
        c.drawRect(skia.Rect(0, H / 2, W, H), by('#FBF3E2'))
        kagit(c, skia.Rect(0, 0, W, H), .35, 2.4, 2)
        c.drawRect(skia.Rect(0, H / 2 - 40, W, H / 2 + 40), by('#8A5A2C', .5 * (1 - p), bulan=22))
        for y in range(420, 1700, 220):
            c.drawLine(0, y, W, y, cz('#7C86B8', 3, .25))
        s = 1.65 + .05 * u
        _kelime(c, 540, lp(760, 960, q), s, p)
        _kelime(c, 540, lp(1290, 960, q), s, 0)
        yaz(c, 'defter', 540, 560, 'egik', 60, '#7A4B32', 1 - q)
        yaz(c, 'mektup', 540, 1082, 'egik', 60, '#7A4B32', 1 - q)
        vinyet(c, .55 + .25 * p, '#2A1408')
        buyuk(c, ['AYNI EL'], 1290, t, k('aynıydı') + .10, [170], ['#D42A3C'])


def _yazan_sef(c, t, yasli, yigin, g=1.0, dis=None, yak=1.0):
    """masada mektup yazan Şef İsmail"""
    oda(c, t, g, sapka=True, dis=dis)
    sal = math.sin(t * 6)
    with kon(c, 520, 1705, 1.18):
        sef(c, t, yasli=yasli, sapka=False, goz='acik', bak=(.1, 1), agiz='uzgun', kas_h=.8, bas_y=14, bas_a=4 + sal * .6, kirp=kirpma(t, 2.0))
    masa(c)
    with kon(c, 850, 1262, 1.05):
        lamba(c, g, t)
    # kâğıt (yatay perspektif), el ve kalem
    c.drawPath(yl('M 330 1300 L 700 1296 L 760 1400 L 280 1406 Z'), by('#0A0618', .4, bulan=10))
    c.drawPath(yl('M 330 1292 L 700 1288 L 760 1392 L 280 1398 Z'), by('#FBF3E2'))
    for i in range(4):
        y = 1312 + i * 21
        c.drawLine(350 - i * 9, y, 350 - i * 9 + (330 if i < 3 else 60 + 200 * ((t * .5) % 1)), y - 1, cz('#2B2A5C', 3, .6))
    ex, ey = 520 + 60 * ((t * .5) % 1) * 2 + sal * 5, 1382 + sal * 2
    c.drawPath(yl(f'M 672 1268 C 704 1310 {ex+130:.0f} {ey-34:.0f} {ex+42:.0f} {ey-4:.0f}'), cz('#1A2148', 58))
    c.drawPath(yl(f'M 668 1262 C 700 1304 {ex+128:.0f} {ey-40:.0f} {ex+40:.0f} {ey-8:.0f}'), cz('#2F3A6C', 52))
    c.drawCircle(ex + 22, ey - 2, 27, by('#E8B994'))
    c.drawLine(ex - 6, ey + 10, ex + 46, ey - 84, cz('#1A1020', 8))
    c.drawLine(ex - 6, ey + 10, ex + 2, ey - 6, cz('#D8AE55', 6))
    # zarf yığını
    for i in range(yigin):
        with kon(c, 205 + (i * 7) % 11 - 5, 1254 - i * 9, 1, (i * 13) % 7 - 3):
            c.drawRoundRect(skia.Rect(-112, -9, 112, 5), 3, 3, by(kar_renk('#F6ECD8', '#D9BE8E', (i * .37) % 1)))
            c.drawLine(-112, 5, 112, 5, cz('#6E4E36', 1.5, .5))


def s4(c, t, d, k):
    a, b, e = k('Şef') - .10, k('Kırk yıl') - .10, k('Ama') - .10
    if t < a:
        u = t
        c.save()
        kamera(c, 560, 1000, 1.05 + .05 * u, -2)
        _masa_ust(c)
        with kon(c, 110, 170, 1):
            kagit_sayfa(c, 860, 1360, satir=92, ust=236)
            _cizgi_yazi(c, 120, 318, 760, 7, 92)
            q = yum(ar(t, k('yazmamıştı') - .15, k('yazmamıştı') + .55))
            yaz(c, 'Oğlun,', 300, 1090, 'el', 96, '#2B2A5C', 1 - .3 * q, hiza='sol')
            with katman(c, 1 - .75 * q, bulan=7 * q):
                yaz(c, 'Kerem', 330, 1240, 'el', 190, '#2B2A5C', hiza='sol')
        c.restore()
        vinyet(c, .65)
    elif t < b:
        u = t - a
        c.save()
        kamera(c, 540, lp(1000, 1030, u), lp(1.02, 1.16, yum(u / (b - a))))
        _yazan_sef(c, t, .25, 2)
        c.restore()
        vinyet(c, .6)
        buyuk(c, ['ŞEF İSMAİL', 'YAZMIŞTI'], 440, t, k('yazmıştı', 0) - .1, [104, 122], ['#FFD08A', '#FFFFFF'])
    elif t < e:
        u = (t - b) / (e - b)
        n = 4
        i = min(n - 1, int(u * n))
        c.save()
        kamera(c, 540, 1040, 1.16 + .03 * i)

        def dis(cc):
            cc.drawRect(skia.Rect(330, 330, 830, 930), by('#000', 1, shader=dg(0, 330, 0, 930, ['#0D1538', '#243168', '#5563A0'])))
            cc.translate(200, 200)
            cc.scale(.6, .6)
            kar(cc, t * 3, 160, 90, 1.6, .9, 8 + i)
        _yazan_sef(c, t * 1.4, lp(.35, 1, i / (n - 1)), 6 + 11 * i, dis=dis)
        c.restore()
        c.drawRect(skia.Rect(0, 0, W, H), by('#FFFFFF', .22 * (1 - cl((u * n - i) / .25))))
        vinyet(c, .6)
        buyuk(c, [f'{[5, 16, 28, 40][i]}. KIŞ'], 440, t, -1, [128])
    else:
        u = (t - e) / (d - e)
        kam = Kam(lp(-60, -10, u), 420, lp(-1480, -1640, yum(u)), hz=950)
        q = yum(ar(t, k('cesaret') - .2, k('edememişti') + .3))

        def arka(cc, km):
            pass

        def on(cc, km):
            golge_yer(cc, km, -370, -60, 180)
            with yerde(cc, km, lp(-360, -420, q), -60):
                sef(cc, t, goz='kapali' if q > .5 else 'acik', bak=(.9, .4), agiz='uzgun', kas_h=1, bas_y=lp(2, 12, q), bas_a=lp(5, -6, q))
                with kon(cc, lp(150, 128, q), lp(-300, -236, q), .40, lp(-12, 14, q)):
                    zarf(cc, 420, 270)
        peron(c, t, kam, 'gece', .9, dict(goz='acik', bak=(.8, .1), agiz='duz'), atki_z=-1600, faz=-.15, on=on, kar_n=200)
        vinyet(c, .65)


def s5(c, t, d, k):
    a, b = k('“Tren') - .18, k('Kurtulan') - .12
    if t < a:
        q = cik(ar(t, .25, .85))

        def ic(cc):
            with kon(cc, 540, 900, 1.05, -4):
                cc.drawRect(skia.Rect(-330, -150, 330, 150), by('#0A0618', .6, bulan=16))
                cc.drawRect(skia.Rect(-330, -156, 330, 144), by('#D9B978'))
                kagit(cc, skia.Rect(-330, -156, 330, 144), .4, 1.4, 2)
                yaz(cc, 'TELGRAF', 0, -70, 'daktilo', 76, '#4A2F1C', aralik=8)
                cc.drawLine(-290, -44, 290, -44, cz('#4A2F1C', 4))
        c.save()
        kamera(c, 540, lp(860, 900, yum(t / a)), lp(1.05, 1.42, yum(t / a)))
        cekmece(c, t, lp(.55, 1, q), 0, .8, ic)
        c.restore()
        vinyet(c, .75)
    elif t < b:
        u = t - a
        c.save()
        kamera(c, 540, 900, 1.02 + .04 * u, -2 + .5 * u)
        _masa_ust(c)
        with kon(c, 540, 900, 1):
            r = skia.Rect(-480, -430, 480, 470)
            c.drawRect(skia.Rect(-470, -414, 494, 492), by('#0A0618', .6, bulan=24))
            c.drawRect(r, by('#DDBE80'))
            c.save()
            c.clipRect(r, True)
            kagit(c, r, .42, 1.8, 2)
            c.drawRect(r, by('#000', .6, shader=rg(0, 0, 700, [('#8A5A2C', 0), ('#8A5A2C', .1), ('#6E3E18', .75)], [0, .6, 1])))
            c.restore()
            yaz(c, 'TELGRAF', 0, -310, 'daktilo', 104, '#4A2F1C', aralik=12)
            c.drawLine(-420, -270, 420, -270, cz('#4A2F1C', 5))
            yaz(c, 'KARDELEN İSTASYONU', 0, -200, 'daktilo', 52, '#6E4A2C')
            m = ['TREN', 'ÇIĞ ALTINDA', 'KALDI']
            for i, (s, kl) in enumerate(zip(m, ('Tren', 'çığ', 'kaldı'))):
                n = int(cl((t - k(kl) + .08) / (.05 * len(s))) * len(s))
                yaz(c, s[:n], -400, -50 + i * 150, 'daktilo', 118, '#2A1810', hiza='sol')
        c.restore()
        vinyet(c, .7)
    else:
        u = t - b
        kam = Kam(200, 420, lp(-1500, -1420, u / 2), hz=820)
        fon(c, kam, 'firtina')
        raylar(c, kam, 'firtina', 40)
        # rayların üstüne inen kar kütlesi
        yg = yl('M -200 1330 C -60 1180 120 1130 300 1010 C 420 930 520 860 700 880 C 900 900 1010 1010 1300 1040 L 1300 760 C 1000 640 800 560 560 600 C 300 640 60 760 -200 820 Z')
        c.drawPath(yg, by('#0F1636', .5, bulan=30))
        c.drawPath(yg, by('#000', 1, shader=dg(0, 560, 0, 1330, ['#E9EFFF', '#B7C4EA', '#7787BC'])))
        r = np.random.default_rng(6)
        for i in range(26):
            x, y, q = r.random() * 1200 - 60, 760 + r.random() * 330, 26 + 66 * r.random()
            c.drawCircle(x, y, q, by('#FFFFFF' if i % 2 else '#9FB0DC', .35, bulan=q * .3))
        # karın altından sızan son ışık
        g = max(0, 1 - u / 1.0)
        isik(c, 600, 940, 260, '#FFB65C', .8 * g)
        kar(c, t, 320, 260, 1.7, 1)
        c.drawRect(skia.Rect(0, 0, W, H), by('#070A1C', .30 + .25 * cl(u)))
        vinyet(c, .8)
        buyuk(c, ['KURTULAN', 'YOK'], 1130, t, k('Kurtulan') - .05, [132, 210], ['#FFFFFF', '#FF7F78'])


def _kapi_acilis(c, t, p, yas_kw, u):
    """şefin odasının kapısı: açılınca kar, ışık ve Zehra"""
    c.drawRect(skia.Rect(0, 0, W, H), by('#000', 1, shader=dg(0, 0, 0, H, ['#1E1A38', '#33284A', '#3E2C40'])))
    for i in range(12):
        c.drawLine(i * 100, 0, i * 100, 1500, cz('#120E26', 3, .5))
    ahsap(c, skia.Rect(-50, 1500, 1200, 2000), '#4E3024', tohum=4)
    r = skia.Rect(250, 420, 830, 1520)
    c.drawRect(r, by('#000', 1, shader=dg(0, 420, 0, 1520, ['#1B2B66', '#5B74BC', '#C9D6F6'])))
    c.save()
    c.clipRect(r, True)
    isik(c, 540, 900, 700, '#DDE8FF', .6 * p)
    with kon(c, 540, 1500, 1.32):
        zehra_ayakta(c, t, **yas_kw)
    c.save()
    c.translate(120, 200)
    c.scale(.75, .75)
    kar(c, t * 1.3, 170, 130, 1.3, 1, 12)
    c.restore()
    c.drawRect(r, by('#0B1230', .55 * (1 - p)))
    c.restore()
    # kanat: açılırken daralır
    w = 580 * (1 - .86 * p)
    kn = skia.Rect(250, 420, 250 + w, 1520)
    c.save()
    c.clipRect(kn, True)
    ahsap(c, kn, '#6B432F', 'dikey', tohum=6)
    c.drawRect(kn, by('#000', .7, shader=dg(250, 0, 250 + w, 0, [('#12061A', .8), ('#12061A', .1)])))
    c.restore()
    if w > 200:
        c.drawCircle(250 + w - 56 * w / 580, 990, 20, by('#E0B45C'))
    c.drawRect(r, cz('#8A5F3C', 34, uc=False))
    # yere düşen ışık
    c.drawPath(yl('M 270 1520 L 810 1520 L 1010 1920 L 70 1920 Z'), by('#000', .75 * p, mod=skia.BlendMode.kScreen, shader=dg(0, 1520, 0, 1920, [('#A9BEF6', .75), ('#A9BEF6', .05)])))


def s6(c, t, d, k):
    a, b, e = k('“Sesli') - .15, k('dedi') + .25, k('kırk') - .1
    ac = k('kapı') - .05
    if t < a:
        p = cik((t - ac) / .7)
        c.save()
        kamera(c, 540, lp(960, 930, yum(t / a)), lp(1.0, 1.22, yum(ar(t, ac, a))))
        _kapi_acilis(c, t, p, dict(goz='acik', bak=(0, .2), agiz='duz'), t)
        c.restore()
        vinyet(c, lp(.8, .6, p))
    elif t < b:
        u = t - a
        kn = 'konus' if math.sin(u * 15) > 0 and t < k('dedi') - .05 else 'gulumse'
        yuz_yakin(c, t, 'zehra', 4.2 + .15 * u, y=H * .43, hava='gece', goz='acik', bak=(-.4, .2), agiz=kn, kas_h=.5, kirp=kirpma(u, 1.7), kar_n=40)
        vinyet(c, .6)
    elif t < e:
        u = t - b
        yuz_yakin(c, t, 'genc', 4.0 + .2 * u, y=H * .43, hava='gece', kar_n=0, goz='acik', bak=(.5, -.1), agiz='konus', kas_h=1.6)
        isik(c, 1000, 900, 900, '#FFB65C', .45)
        vinyet(c, .65)
    else:
        u = t - e
        yuz_yakin(c, t, 'zehra', 5.3 + .25 * u, y=H * .52, hava='gece', goz='acik', bak=(0, .05), agiz='duz', kas_h=.9, yas=cl((u - .3) / 1.6) * .8, kar_n=40)
        vinyet(c, .75)
        buyuk(c, ['40 YILDIR', 'BİLİYORDU'], 420, t, k('yıldır') - .1, [112, 132], ['#FFFFFF', '#FF7F78'])


def s7(c, t, d, k):
    a = k('Cevabı') - .15
    u = t / a
    kam = Kam(lp(-40, 0, cl(u)), 400, lp(-1500, -1850, cl(u * .9)) + (t - a) * 25 * (t > a), hz=1010)
    peron(c, t, kam, 'gece', .9, dict(goz='acik', bak=(-.9, -.2), agiz='gulumse'), atki_z=-2000, faz=-.15, kar_n=200)
    vinyet(c, .6)
    if t < a:
        buyuk(c, ['KİMİ', 'BEKLEDİ?'], 440, t, k('kimi') - .1, [120, 170], ['#FFFFFF', '#FF7F78'])
    else:
        bitis(c, t - a, 'SON BÖLÜM', 'Yarın 18:00’de', 'Takip et, kaçırma')


SAHNELER = [dict(ciz=s0, bas=.05, son=.40), dict(ciz=s1, bas=.15, son=.50, gecis='eri', gs=.35), dict(ciz=s2, bas=.12, son=.45, gecis='eri', gs=.35),
            dict(ciz=s3, bas=.12, son=.75), dict(ciz=s4, bas=.15, son=.45, gecis='siyah', gs=.4), dict(ciz=s5, bas=.20, son=.75, gecis='siyah', gs=.5),
            dict(ciz=s6, bas=.25, son=.60, gecis='siyah', gs=.5), dict(ciz=s7, bas=.15, son=.20, gecis='siyah', gs=.5)]
KUYRUK = 1.5
YOGUNLUK = [(0, 0, .8), (0, 'Hepsi', .5), (0, 'Ve annesinin', .6), (1, 0, .3), (1, '“Anne', .6), (1, 'Geliyorum', .8), (2, 0, .75), (2, 'Ama', .3), (2, 'pul', .12), (3, 0, .3),
            (3, 'Ve donup', .12), (3, 'El', .1), (3, 'aynıydı', .0), (3, -.1, .1), (4, 0, .35), (4, 'yazmıştı', .8), (4, 'Kırk', .85), (4, 'cesaret', .5), (5, 0, .25), (5, '“Tren', .15),
            (5, 'Kurtulan', .0), (5, -.1, .0), (6, 0, .0), (6, 'Gelen', .3), (6, '“Sesli', .4), (6, 'yıldır', .7), (7, 0, .6), (7, 'Cevabı', .95), (7, -.1, .8)]
RUZGAR = [(0, 0, .3), (0, 'Ve annesinin', .7), (1, 0, .2), (1, 'Geliyorum', .5), (2, 0, .15), (3, 0, .12), (4, 0, .15), (4, 'Ama', .8), (5, 0, .15), (5, 'Kurtulan', 2.2), (5, -.05, 1.2),
          (6, 0, .3), (6, 'kapı', 1.4), (6, '“Sesli', .5), (7, 0, .8)]
EFEKT = [(0, 0, 'gum', .8), (0, .05, 'kagit', .7), (0, 'Hepsi', 'kagit', .7), (1, .1, 'kagit', .8), (2, .1, 'kagit', .6), (2, .5, 'kagit', .6), (2, .9, 'kagit', .6), (2, 1.3, 'kagit', .6),
         (2, 'pul', 'gum', 1.0), (3, 'yanına', 'kagit', .9), (3, 'kaldı', 'kalp', 1.0), (3, 'yazısı', 'kalp', 1.1), (3, 'aynıydı', 'gum', 1.4), (4, 'Şef', 'gum', .7), (4, 'Kırk', 'kagit', .6),
         (4, 'boyunca', 'kagit', .6), (4, 'her', 'kagit', .6), (5, .2, 'cekmece', 1.0), (5, '“Tren', 'tik', .8), (5, 'çığ', 'tik', .8), (5, 'altında', 'tik', .8), (5, 'kaldı', 'tik', .8),
         (5, 'Kurtulan', 'cig', 1.0, -.6), (5, 'yok', 'gum', 1.3), (6, 'kapı', 'kapi', 1.2), (6, 'Gelen', 'gum', .7), (6, 'yıldır', 'gum', 1.1), (7, 'kimi', 'gum', .8), (7, 'Cevabı', 'ters', .9, -1.0)]
