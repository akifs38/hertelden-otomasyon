"""Her Gün İlk Kez, 3. bölüm (final): Günaydın Nermin"""
import math

import skia

from .cizim import W, H, by, cz, dg, rg, yl, kon, kar_renk, lp, cl, katman, isik, yaz, ar, yum, gen, cik, vinyet, kamera
from .ortak import buyuk, etiket, kirpma
from .hergun_ortak import (iki_kisi, yakin, papatya, cay, bitis_hg, bokeh_sahil, bos_masa, cerceve, portre, ceket_cebi, el_ele, el_papatya, konus,
                           _ani, SAAT)

N = dict(goz='acik', bak=(.8, -.4), agiz='gulumse')
Y = dict(goz='acik', bak=(-.8, -.1), agiz='gulumse')


def s0(c, t, d, k):
    a = k('“Günaydın') - .10
    if t < a:
        u = t
        yakin(c, t, 'yusuf', 3.3 + .12 * u, y=H * .46, goz='acik', bak=(-.5, .1), agiz='duz', kirp=kirpma(u, 1.0), cep_papatya=True)
        vinyet(c, .5)
        buyuk(c, ['7 YIL SONRA', 'İLK KEZ'], 430, t, -1, [112, 112], ['#FFFFFF', '#FFD27A'])
    else:
        u = t - a
        yakin(c, t, 'yusuf', 3.6 + .1 * u, y=H * .46, goz='acik', bak=(-.5, .1), agiz=konus(t, a + .05, a + 1.0) or 'gulumse', kas_h=.4, cep_papatya=True)
        vinyet(c, .55)
        buyuk(c, ['“GÜNAYDIN', 'NERMİN.”'], 430, t, a, [118, 118], ['#FFFFFF', '#FFD27A'])


def s1(c, t, d, k):
    a, b = k('Yusuf') - .10, k('“Bunu') - .10
    if t < a:
        u = t / a
        iki_kisi(c, t, 'sabah', nermin=dict(goz='acik', bak=(.7, -.4), agiz='duz', kas_h=1.0, _titre=1.0), yusuf=dict(Y, cep_papatya=True),
                 n_el='cay', cam=(lp(430, 420, u), lp(1380, 1370, u), lp(2.7, 2.9, u)), on_plan=False)
        vinyet(c, .55)
    elif t < b:
        u = (t - a) / (b - a)
        bokeh_sahil(c, t, 'sabah')
        el_papatya(c, t, 540, lp(1700, 1080, cik(u * 1.4)), 1.0, lp(10, -2, u))
        vinyet(c, .5)
    else:
        u = t - b
        yakin(c, t, 'yusuf', 3.3 + .1 * u, y=H * .46, goz='acik', bak=(-.5, .1), agiz=konus(t, b + .05, d - .4) or 'gulumse', kas_h=.3)
        with kon(c, 830, 1290, 2.0, -20 + 3 * math.sin(t * 2)):
            papatya(c, 0, 0, 1, 0, sap=220)
        vinyet(c, .5)


def s2(c, t, d, k):
    a, b = k('bir papatya') - .10, k('“Dokuzda') - .10
    if t < b:
        u = t / b
        kn = k('bir not')
        pa = None if t < a - .8 else cik(ar(t, a - .1, a + .8))
        na = None if t < kn - .8 else cik(ar(t, kn - .1, kn + .8))
        c.save()
        kamera(c, 540, 1000, lp(1.0, 1.06, u))
        ceket_cebi(c, t, pa, na, el_p=cik(ar(t, a - .8, a - .3)) * (1 - ar(t, b - .5, b)))
        c.restore()
        vinyet(c, .65)
        etiket(c, 'Her gece', 470, cik((t - .1) / .4), 80, '#DDE6FF')
    else:
        u = t - b
        c.save()
        kamera(c, 540, 980, 1.25 + .05 * u, -4)
        c.drawRect(skia.Rect(-200, -200, 1300, 2200), by('#2A2238'))
        with kon(c, 540, 980, 1.8, -3):
            c.drawRect(skia.Rect(-220, -150, 220, 150), by('#000', .5, bulan=20))
            c.drawRect(skia.Rect(-220, -150, 220, 150), by('#F4ECDA'))
            from .mekan import el_yazi
            el_yazi(c, 'Dokuzda,', -180, -40, 72, ar(t, b + .05, b + .9))
            el_yazi(c, 'çay bahçesi.', -180, 50, 72, ar(t, b + .7, d - .4))
            papatya(c, 170, 120, .55, 30, sap=0)
        c.restore()
        c.drawRect(skia.Rect(0, 0, W, H), by('#0B1030', .30))
        isik(c, 540, 900, 700, '#FFE2B0', .35)
        vinyet(c, .6)


def s3(c, t, d, k):
    an = [k('Elli') - .10, k('çocuklarını') - .10, k('ilk papatyayı') - .10]
    yakin(c, t, 'yusuf', 3.0 + .1 * t, y=H * .46, goz='acik', bak=(-.2, -.6), agiz='gulumse', kas_h=.8, yas=ar(t, an[2], d) * .6, cep_papatya=True)
    c.drawRect(skia.Rect(0, 0, W, H), by('#0A0A18', .35 * cl(t / .6)))
    resim = [('cift', 'bizim düğün', -8, 300, 820), ('cocuklar', 'Ali ve Elif', 7, 780, 900), ('papatya', 'ilk papatya', -3, 540, 1060)]
    for i, (kim, alt, aci, x, y) in enumerate(resim):
        q = cik((t - an[i]) / .5)
        if q <= 0:
            continue
        with katman(c, cl(q * 1.2)):
            cerceve(c, lp(540, x, q), lp(1500, y, q) + 8 * math.sin(t * 1.3 + i), lp(.4, .78 if i < 2 else .9, q), lp(aci * 3, aci, q),
                    lambda cc, kk=kim: portre(cc, kk, t=t), alt=alt)
    vinyet(c, .55)


def s4(c, t, d, k):
    a = k('Nermin') - .10
    if t < a:
        u = t / a
        c.save()
        kamera(c, 540, 1100, lp(1.0, 1.08, u))
        el_ele(c, t, 'sabah', p=cik(u * 1.6))
        c.restore()
        vinyet(c, .5)
    else:
        u = t - a
        yakin(c, t, 'nermin', 3.3 + .12 * u, y=H * .47, goz='acik' if u < 1.2 else 'kapali', bak=(.6, -.5), agiz=konus(t, k('“Sen') + .05, d - .4) or 'gulumse',
              kas_h=.8, yas=cl(u / 1.5) * .8)
        vinyet(c, .5)


def s5(c, t, d, k):
    a = k('Güneş') - .10
    if t < a:
        u = t / a
        iki_kisi(c, t, 'aksam', nermin=dict(goz='kapali', agiz='gulumse', bas_a=6), yusuf=dict(goz='kapali', agiz='gulumse', bas_a=-6, cep_papatya=True),
                 n_el='uzat', y_el='uzat', cay_n=False, cay_y=False, papatya_masada=True, cam=(540, lp(1180, 1150, u), lp(1.3, 1.4, u)))
        vinyet(c, .45)
    else:
        u = t - a
        g = yum(ar(t, k('bakışları') - .2, k('bakışları') + 1.0))
        yakin(c, t, 'yusuf', 3.2 + .12 * u, y=H * .46, saat='aksam', goz='acik', bak=(lp(-.5, .5, g), lp(.1, -.8, g)), agiz='gulumse' if g < .5 else 'duz',
              kas_h=lp(.3, 0, g), cep_papatya=True)
        c.drawRect(skia.Rect(0, 0, W, H), by('#2A1A3A', .30 * g))
        vinyet(c, lp(.5, .7, g))


def s6(c, t, d, k):
    a = k('“Günaydın') - .10
    if t < a:
        u = t / a
        iki_kisi(c, t, 'sabah', nermin=dict(N, bak=(.6, -.7)), y_ayakta=dict(x=lp(860, 780, u), y=lp(1640, 1740, u), s=lp(1.15, 1.28, u), yuru=1 - yum(ar(u, .7, 1)),
                 uzat=yum(ar(u, .6, 1)) * .9, bak=(-.8, .4), agiz='gulumse'), cay_y=False, cam=(600, 1160, 1.5))
        vinyet(c, .42)
        etiket(c, 'Ertesi sabah', 470, cik((t - .1) / .4), 80, '#FFFFFF')
    else:
        u = t - a
        yakin(c, t, 'nermin', 3.3 + .1 * u, y=H * .47, goz='acik', bak=(.55, -.75), agiz='gulumse', kas_h=.7, yas=cl(u / 1.4) * .6, kirp=kirpma(u, 1.0))
        vinyet(c, .45)
        with kon(c, W / 2, 440, 1):
            yaz(c, '2.557. GÜN', 0, 0, 'siyah', 112, '#FFFFFF', cik(u / .4), golge=1)


def s7(c, t, d, k):
    a = k('Bu akşam') - .10
    u = t / d
    iki_kisi(c, t, 'sabah', nermin=dict(N, kirp=kirpma(t, .2)), yusuf=dict(Y, agiz=konus(t, 0, 99, 8) or 'gulumse', cep_papatya=True), y_el='uzat',
             papatya_masada=True, cam=(540, lp(1215, 1080, yum(u)), lp(1.55, 1.05, yum(u))))
    vinyet(c, .45)
    c.drawRect(skia.Rect(0, 0, W, H), by('#0A0E20', .45 * yum(ar(t, a - .4, a + .4))))
    buyuk(c, ['SEVMEK BAZEN', 'HER GÜN', 'YENİDEN SEÇMEKTİR'], 430, t, .1, [92, 92, 92], ['#FFFFFF', '#FFFFFF', '#FFD27A'], a=1 - ar(t, a - .3, a))
    if t >= a - .1:
        bitis_hg(c, t - a + .1, 'SON', 'Bu akşam sevdiğine söyle', 'Takip et, yeni hikâye geliyor')


SAHNELER = [dict(ciz=s0, bas=.05, son=.45), dict(ciz=s1, bas=.15, son=.45, gecis='eri', gs=.30), dict(ciz=s2, bas=.25, son=.50, gecis='siyah', gs=.45),
            dict(ciz=s3, bas=.20, son=.50, gecis='beyaz', gs=.45), dict(ciz=s4, bas=.20, son=.50, gecis='eri', gs=.35),
            dict(ciz=s5, bas=.20, son=.55, gecis='eri', gs=.40), dict(ciz=s6, bas=.25, son=.50, gecis='beyaz', gs=.45), dict(ciz=s7, bas=.25, son=.30, gecis='eri', gs=.40)]
KUYRUK = 1.8
MAJOR = (6, '“Günaydın')
YOGUNLUK = [(0, 0, .40), (0, '“Günaydın', .20), (1, 0, .35), (1, '“Bunu', .45), (2, 0, .45), (2, '“Dokuzda', .60), (3, 0, .70), (3, 'ilk papatyayı', .90),
            (4, 0, .60), (4, 'Nermin', .80), (5, 0, .70), (5, 'Güneş', .40), (5, 'uzaklaştı', .15), (6, 0, .30), (6, '“Günaydın', .65), (7, 0, .80),
            (7, 'Bu akşam', .95), (7, -.1, .85)]
RUZGAR = [(0, 0, .3), (2, 0, .15), (3, 0, .2), (5, 0, .35), (6, 0, .35), (7, 0, .3)]
EFEKT = [(0, 0, 'gum', .6), (0, '“Günaydın', 'kalp', 1.0), (1, 0, 'bardak', .8), (1, 0, 'bardak', .5, .22), (1, 'çıkardı', 'ters', .5, -.3),
         (2, 'bir papatya', 'kagit', .4), (2, 'bir not', 'kagit', .6), (2, '“Dokuzda', 'kalem', .8), (3, 'Elli', 'kagit', .6), (3, 'çocuklarını', 'kagit', .6),
         (3, 'ilk papatyayı', 'kagit', .6), (4, 'Nermin', 'kalp', .6), (5, 0, 'dalga', .3), (5, 'uzaklaştı', 'gum', .5), (6, 0, 'marti', .6),
         (6, '“Günaydın', 'kalp', .7), (7, 'Bu akşam', 'ters', .7, -.6)]
