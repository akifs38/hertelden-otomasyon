"""Her Gün İlk Kez, 1. bölüm: Papatya"""
import math

import skia

from .cizim import W, H, by, cz, dg, rg, yl, kon, kar_renk, lp, cl, katman, isik, yaz, ar, yum, gen, cik, vinyet, kamera
from .ortak import buyuk, etiket, kirpma
from .kisiler import TEN_Y
from .hergun_ortak import (el_papatya, sahil, iki_kisi, yakin, papatya, cay, defter, bitis_hg, bokeh_sahil, yusuf_ayakta, konus, sayac_yazi, masa_on,
                           oturan_ust, oturan_el, sandalye_arka, hava_efekti, ampuller, yapraklar, SAAT)

N = dict(goz='acik', bak=(.8, -.4), agiz='gulumse')   # Nermin, Yusuf'a bakar
Y = dict(goz='acik', bak=(-.8, -.1), agiz='gulumse')


def s0(c, t, d, k):
    a = k('ilk') - .12
    if t < a:
        u = t / a
        iki_kisi(c, t, 'sabah', nermin=dict(N, bak=(.7, -.7), kirp=kirpma(t, 1.1)),
                 y_ayakta=dict(x=770, y=1740, s=1.28, uzat=lp(.55, .95, yum(u * 1.6)), bak=(-.8, .4), agiz='gulumse', kirp=kirpma(t, 2.0)),
                 cay_y=False, cam=(lp(560, 600, u), lp(1215, 1150, u), lp(1.42, 1.62, yum(u))))
        vinyet(c, .45)
    else:
        u = t - a
        yakin(c, t, 'nermin', 3.3 + .12 * u, y=H * .47, goz='acik', bak=(.55, -.75), agiz='gulumse', kirp=kirpma(u, 1.4), kay=u * 20)
        with kon(c, 830, 1260, 2.0, -25 + 3 * math.sin(t * 2)):
            papatya(c, 0, 0, 1, 0, sap=220)
        vinyet(c, .5)
    buyuk(c, ['2.555 GÜNDÜR', 'İLK KEZ TANIŞIYOR'], 430, t, -1, [124, 84], ['#FFFFFF', '#FFD27A'])


def s1(c, t, d, k):
    a, b = k('sahildeki') - .10, k('elinde') - .10
    if t < a:
        u = t / a
        c.save()
        kamera(c, 540, lp(960, 1000, u), lp(1.0, 1.08, u))
        sahil(c, t, 'sabah', kay=lp(0, 60, u))
        c.restore()
        vinyet(c, .35)
        etiket(c, 'Her sabah, saat 09.00', 470, cik((t - .1) / .4), 76, '#FFFFFF')
    elif t < b:
        u = (t - a) / (b - a)
        iki_kisi(c, t, 'sabah', nermin=dict(N, bak=(.9, -.2), agiz='duz'), yusuf_var=True,
                 y_ayakta=dict(x=lp(980, 860, u), y=lp(1480, 1600, u), s=lp(.78, 1.0, u), yuru=1, bak=(-.6, .1), agiz='gulumse'),
                 cay_y=False, cam=(lp(600, 640, u), 1180, 1.35))
        vinyet(c, .4)
    else:
        u = t - b
        bokeh_sahil(c, t, 'sabah', kay=u * 40)
        el_papatya(c, t, 540, 1040 + 10 * math.sin(t * 5), 1.0, lp(-6, 4, yum(u / 1.6)))
        vinyet(c, .5)


def s2(c, t, d, k):
    a = k('“Günaydın') - .10
    e = k('miyim') + .45
    if t < a:
        u = t / a
        iki_kisi(c, t, 'sabah', nermin=dict(N, bak=(.9, -.3), agiz='duz'),
                 y_ayakta=dict(x=lp(860, 790, u), y=lp(1600, 1730, u), s=lp(1.0, 1.25, u), yuru=1 - yum(ar(u, .8, 1)), bak=(-.8, .2), agiz='gulumse'),
                 cay_y=False, cam=(600, 1200, 1.40))
        # "hep aynı": aynı yürüyüşün soluk tekrarları (önceki günler)
        if u < .8:
            for j, (dx, dy, al) in enumerate(((70, -60, .38), (140, -120, .22))):
                c.save()
                kamera(c, 600, 1200, 1.40)
                uu = max(0, u - .18 * (j + 1))
                with katman(c, al * (1 - ar(u, .5, .8))):
                    with kon(c, lp(860, 790, uu) + dx, lp(1600, 1730, uu) + dy, lp(1.0, 1.25, uu) * .9):
                        yusuf_ayakta(c, t - .25 * (j + 1), yuru=1, bak=(-.8, .2), agiz='gulumse')
                c.restore()
        vinyet(c, .4)
    else:
        u = t - a
        yakin(c, t, 'yusuf', 3.2 + .10 * u, y=H * .46, goz='acik', bak=(-.55, .25), agiz=konus(t, a + .05, e - .45) or 'gulumse',
              kirp=kirpma(u, .6), kay=-u * 20, bas_a=lp(0, -4, yum(u)), cep_papatya=True)
        vinyet(c, .45)


def s3(c, t, d, k):
    a, b = k('gülümser') - .12, k('“Otur') - .12
    if t < b:
        u = t
        g = yum(ar(t, a, a + .5))
        yakin(c, t, 'nermin', 3.25 + .10 * u, y=H * .46, goz='acik', bak=(lp(.2, .6, g), lp(-.2, -.75, g)), agiz='gulumse' if g > .4 else 'duz',
              kas_h=lp(0, .5, g), kirp=kirpma(u, 2.2), kay=u * 15)
        vinyet(c, .45)
    else:
        u = t - b
        iki_kisi(c, t, 'sabah', nermin=dict(N, agiz=konus(t, b + .05, d - .5) or 'gulumse', kirp=kirpma(u, .8)),
                 yusuf=dict(Y, agiz='gulumse', cep_papatya=True, kirp=kirpma(u, 1.7)), n_el='uzat' if u < 1.4 else 'cay', papatya_masada=True,
                 cam=(lp(540, 560, u / 3), lp(1215, 1200, u / 3), lp(1.55, 1.62, u / 3)))
        vinyet(c, .4)


GUNLER = [('sabah', '312. GÜN'), ('bulut', '904. GÜN'), ('sonbahar', '1.486. GÜN'), ('kis', '2.017. GÜN'), ('sabah', '2.555. GÜN')]


def s4(c, t, d, k):
    n = len(GUNLER)
    u = t / d * n
    i = min(n - 1, int(u))
    saat, gun = GUNLER[i]
    q = u - i
    gul = q > .55
    iki_kisi(c, t, saat, nermin=dict(goz='kapali' if gul else 'acik', bak=(.8, -.2), agiz='gulumse', bas_a=-6 * yum(ar(q, .55, .7)),
                                     kirp=0 if gul else kirpma(t, .3)),
             yusuf=dict(goz='acik', bak=(-.8, -.2), agiz='gulumse' if gul else (konus(q, .02, .55, 40) or 'duz'), cep_papatya=True,
                        bas_a=4 * math.sin(t * 6) * (not gul)),
             y_el='uzat' if not gul else 'masa', papatya_masada=True, cam=(560, 1200, lp(1.48, 1.56, q)))
    vinyet(c, .45)
    c.drawRect(skia.Rect(0, 0, W, H), by('#FFFFFF', .35 * (1 - cl(q / .2))))
    with kon(c, W / 2, 430, 1 + .10 * (1 - cl(q / .3))):
        yaz(c, gun, 0, 0, 'siyah', 118, '#FFFFFF', 1, golge=1)


def s5(c, t, d, k):
    a, b, e = k('“Yarın') - .15, k('Nermin') - .12, k('“Gel') - .05
    if t < b:
        u = t / b
        kald = yum(ar(t, a - .4, a + .4))
        iki_kisi(c, t, 'sabah', nermin=dict(N, bak=(.7, -.8)),
                 y_ayakta=dict(x=780, y=1740, s=1.28, papatya_=False, sapka_kaldir=kald, bak=(-.8, .4), agiz=konus(t, a, b - .2) or 'gulumse'),
                 cay_y=False, papatya_masada=True, cam=(lp(600, 620, u), 1150, lp(1.55, 1.62, u)))
        vinyet(c, .4)
        etiket(c, 'Saat 10.00', 470, cik((t - .05) / .4), 70, '#FFFFFF')
    else:
        u = t - b
        yakin(c, t, 'nermin', 3.4 + .08 * u, y=H * .46, goz='acik', bak=(.55, -.7), agiz=konus(t, e, e + .35, 20) or 'gulumse', kas_h=.4,
              kirp=kirpma(u, 1.0), kay=u * 15)
        vinyet(c, .45)


def s6(c, t, d, k):
    a, b = k('eski') - .12, k('“Bugün') - .10
    if t < a:
        u = t / a
        iki_kisi(c, t, 'sabah', nermin=dict(goz='acik', bak=(.9, 0), agiz='gulumse', bas_a=-3), yusuf_var=False, papatya_masada=True,
                 masa_ic=lambda cc: cay(cc, 150, 14, .9, dolu=0, t=t, buhar=0), cam=(lp(560, 520, u), 1200, lp(1.45, 1.6, yum(u))))
        # boş sandalye
        c.save()
        kamera(c, lp(560, 520, u), 1200, lp(1.45, 1.6, yum(u)))
        c.restore()
        vinyet(c, .5)
    else:
        satir = ['2.552. gün: Yine geldi. Papatya getirdi.', '2.553. gün: Aynı fıkra. Yine güldüm.', '2.554. gün: Yarın da gelsin.']
        p = ar(t, b + .05, d - .45)
        c.save()
        kamera(c, 540, lp(1000, 1060, ar(t, a, d)), lp(1.0, 1.08, ar(t, a, d)), -1)
        defter(c, t, satir, 'Bugün de bana âşık oldu.' if t >= b else None, p, gun='2.555. gün')
        c.restore()
        vinyet(c, .5)


def s7(c, t, d, k):
    a = k('Devamı') - .15
    if t < a:
        u = t
        yakin(c, t, 'nermin', 3.3 + .16 * u, y=H * .47, goz='kapali' if t > k('her') else 'acik', bak=(.2, .6), agiz='gulumse', kas_h=.9,
              yas=ar(t, k('her') - .2, a), kay=u * 10)
        vinyet(c, .55)
        buyuk(c, ['NEDEN', 'TANIMIYOR GİBİ?'], 440, t, k('neden') - .1, [130, 86], ['#FFFFFF', '#FFD27A'])
    else:
        u = t - a
        iki_kisi(c, t, 'sabah', nermin=dict(goz='kapali', agiz='gulumse'), yusuf_var=False, papatya_masada=True, cam=(540, 1220, 1.5 + .05 * u))
        bitis_hg(c, u, '2. BÖLÜM', 'Yarın 18:00’de', 'Takip et, kaçırma')
        vinyet(c, .45)


SAHNELER = [dict(ciz=s0, bas=.05, son=.40), dict(ciz=s1, bas=.18, son=.40, gecis='beyaz', gs=.40), dict(ciz=s2, bas=.12, son=.40, gecis='eri', gs=.30),
            dict(ciz=s3, bas=.18, son=.45, gecis='eri', gs=.30), dict(ciz=s4, bas=.15, son=.40, gecis='eri', gs=.30),
            dict(ciz=s5, bas=.15, son=.45, gecis='eri', gs=.30), dict(ciz=s6, bas=.20, son=.70, gecis='siyah', gs=.5), dict(ciz=s7, bas=.20, son=.20, gecis='siyah', gs=.45)]
KUYRUK = 1.5
YOGUNLUK = [(0, 0, .70), (0, 'ilk', .55), (1, 0, .55), (1, 'elinde', .65), (2, 0, .55), (2, '“Günaydın', .40), (3, 0, .45), (3, '“Otur', .60), (4, 0, .75),
            (4, 'Nermin', .80), (5, 0, .55), (5, '“Gel', .45), (6, 0, .35), (6, '“Bugün', .65), (6, -.3, .8), (7, 0, .55), (7, 'neden', .40), (7, 'Devamı', .95),
            (7, -.1, .8)]
RUZGAR = [(0, 0, .35), (1, 0, .45), (3, 0, .3), (6, 0, .25), (7, 0, .3)]
EFEKT = [(0, 0, 'gum', .7), (0, 'ilk', 'kalp', .8), (1, 0, 'marti', .7), (1, 'sahildeki', 'dalga', .25), (1, 'elinde', 'ters', .5, -.3),
         (2, '“Günaydın', 'kalp', .5), (3, '“Otur', 'bardak', .8, .6), (4, 0, 'bardak', .5, .3), (4, 'Nermin', 'marti', .4),
         (5, '“Yarın', 'ters', .4, -.3), (5, '“Gel', 'kalp', .7), (6, 0, 'dalga', .25), (6, 'eski', 'kagit', .8), (6, '“Bugün', 'kalem', .9),
         (7, 'neden', 'gum', .8), (7, 'Devamı', 'ters', .9, -.9)]
