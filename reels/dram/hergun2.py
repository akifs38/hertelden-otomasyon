"""Her Gün İlk Kez, 2. bölüm: Elli yıl önce"""
import math

import skia

from .cizim import W, H, by, cz, dg, rg, yl, kon, kar_renk, lp, cl, katman, isik, yaz, ar, yum, gen, cik, vinyet, kamera
from .mekan import ahsap
from .ortak import buyuk, etiket, kirpma
from .hergun_ortak import (iki_kisi, yakin, papatya, cay, bitis_hg, bokeh_ic, bos_masa, anahtar, cerceve, portre, konus, _ani, SAAT)

N = dict(goz='acik', bak=(.8, -.4), agiz='gulumse')
Y = dict(goz='acik', bak=(-.8, -.1), agiz='gulumse')


def s0(c, t, d, k):
    a = k('Çünkü') - .12
    if t < a:
        u = t / a
        iki_kisi(c, t, 'sabah', nermin=dict(N, agiz='gulumse', kirp=kirpma(t, .9)), yusuf=dict(Y, agiz=konus(t, .2, a - .3) or 'gulumse', cep_papatya=True),
                 y_el='uzat', papatya_masada=True, cam=(lp(520, 470, u), lp(1215, 1180, u), lp(1.5, 1.75, yum(u))))
        vinyet(c, .45)
        buyuk(c, ['50 YILLIK EŞİNE', 'YABANCI GİBİ'], 430, t, -1, [104, 104], ['#FFFFFF', '#FFD27A'])
    else:
        u = t - a
        yakin(c, t, 'yusuf', 3.3 + .1 * u, y=H * .46, goz='acik', bak=(-.5, -.2), agiz='gulumse', kirp=kirpma(u, .5), cep_papatya=True)
        vinyet(c, .5)
        buyuk(c, ['ONU', 'HATIRLAMIYOR'], 430, t, k('hatırlamıyor') - .15, [96, 104], ['#FFFFFF', '#FF8C7A'])


def s1(c, t, d, k):
    a, b = k('Önce') - .10, k('sonra') - .10
    if t < a:
        u = t / a
        yakin(c, t, 'yusuf', 3.2 + .1 * u, y=H * .46, arka='ic', yasli=.85, sapka=False, goz='acik', bak=(math.sin(t * 1.3) * .8, .2), agiz='duz',
              kas_h=.7 * math.sin(t * .9) ** 2)
        c.drawRect(skia.Rect(0, 0, W, H), by('#8A7A70', .18, mod=skia.BlendMode.kColor))
        vinyet(c, .55)
        etiket(c, '7 yıl önce', 470, cik((t - .1) / .4), 84, '#FFF3DC')
    elif t < b:
        u = (t - a) / (b - a)
        c.save()
        kamera(c, 540, 960, 1.0 + .08 * u)
        ahsap(c, skia.Rect(-200, -200, 1300, 2200), '#6B4A34', 'yatay', 12, 9)
        isik(c, 700, 600, 1000, '#FFE2B0', .45)
        with katman(c, 1, bulan=18 * yum(u)):
            anahtar(c, 380, 900, 1.6, -18, lp(1, .25, yum(u)))
            anahtar(c, 560, 1060, 1.3, 24, lp(1, .15, yum(u * 1.3)))
        c.restore()
        vinyet(c, .55)
    else:
        u = t - b
        harf = 'Nermin'
        n = len(harf) - int(cl(u / 1.4) * len(harf))
        c.save()
        kamera(c, 540, 980, 1.0 + .06 * u)
        ahsap(c, skia.Rect(-200, -200, 1300, 2200), '#5E3A2A', 'dikey', 12, 3)
        isik(c, 800, 500, 1000, '#FFE2B0', .4)
        cerceve(c, 540, 900, 1.25, -3, lambda cc: portre(cc, 'cift', t=t), alt=harf[:n] if n > 0 else ' ', sepya=.6)
        with katman(c, cl(u / 1.4) * .7):
            c.drawRect(skia.Rect(0, 0, W, H), by('#0A0A14', .0))
        c.restore()
        c.drawRect(skia.Rect(0, 0, W, H), by('#000', .35 * cl(u / 1.4), shader=rg(540, 900, 900, [('#000', 0), ('#000', .2), ('#000', 1)], [0, .5, 1])))
        vinyet(c, .55)


def s2(c, t, d, k):
    a, b = k('baktı') - .15, k('“Siz') - .10
    e = k('hanımefendi') + .55
    if t < b:
        u = t
        g = yum(ar(t, a, a + .4))
        yakin(c, t, 'nermin', 3.1 + .1 * u, y=H * .47, arka='ic', yasli=.9, goz='acik', bak=(lp(.2, .7, g), lp(.5, -.3, g)), agiz='gulumse', el='cay',
              kirp=kirpma(u, 1.4))
        with kon(c, 540, H * .47 + 3.1 * 380, 3.1):
            cay(c, 0, 0, .45, t=t)
        vinyet(c, .5)
    elif t < e:
        u = t - b
        yakin(c, t, 'yusuf', 3.3 + .14 * u, y=H * .46, arka='ic', yasli=.9, sapka=False, goz='acik', bak=(-.6, -.1), agiz=konus(t, b, e - .5) or 'duz',
              kas_h=.9, bas_a=lp(0, 6, yum(u)))
        vinyet(c, .55)
    else:
        u = t - e
        yakin(c, t, 'nermin', 3.6 + .2 * u, y=H * .47, arka='ic', yasli=.9, goz='acik', bak=(.7, -.3), agiz='duz', kas_h=1.2, yas=ar(u, .2, 1.2),
              kay=math.sin(t * 40) * 3 * (u < .25))
        vinyet(c, .65)


def s3(c, t, d, k):
    a = k('Sabah') - .10
    if t < a:
        u = t
        yakin(c, t, 'nermin', 3.4 + .1 * u, y=H * .47, arka='gece', yasli=.9, goz='kapali', agiz='uzgun', kas_h=1.0, yas=cl(.4 + u / 2))
        c.drawRect(skia.Rect(0, 0, W, H), by('#0A1238', .35))
        vinyet(c, .7)
    else:
        u = (t - a) / (d - a)
        bos_masa(c, t, 'sabah', cam=(lp(540, 540, u), lp(1150, 1215, u), lp(1.2, 1.5, yum(u))))
        c.drawRect(skia.Rect(0, 0, W, H), by('#FFE9C8', .25 * (1 - cl(u * 3)), mod=skia.BlendMode.kScreen))
        vinyet(c, .4)


def s4(c, t, d, k):
    a = k('“Günaydın') - .10
    e = k('Yusuf') + .5
    if t < a:
        u = t / a
        iki_kisi(c, t, 'sabah', ani=True, nermin=dict(yasli=0, goz='acik', bak=(.7, -.7), agiz='gulumse', kirp=kirpma(t, .4)),
                 y_ayakta=dict(x=770, y=1740, s=1.28, yasli=0, uzat=lp(.4, .95, yum(u)), bak=(-.8, .4), agiz='gulumse'), cay_y=False,
                 cam=(lp(560, 600, u), lp(1215, 1160, u), lp(1.45, 1.6, u)))
        etiket(c, '50 yıl önce', 470, cik((t - .1) / .4), 84, '#FFF3DC')
    else:
        u = t - a
        yakin(c, t, 'yusuf', 3.3 + .1 * u, y=H * .46, ani=True, yasli=0, goz='acik', bak=(-.5, .25), agiz=konus(t, a + .05, e - .45) or 'gulumse',
              kirp=kirpma(u, 1.2))
        with kon(c, 840, 1300, 2.0, -25 + 3 * math.sin(t * 2)):
            papatya(c, 0, 0, 1, 0, sap=220)
        _ani(c, .2)
    vinyet(c, .45)


def s5(c, t, d, k):
    a, b = k('Yusuf') - .10, k('“Ben') - .10
    if t < a:
        u = t / a
        iki_kisi(c, t, 'sabah', nermin=dict(goz='acik', bak=(.9, .2), agiz='duz', yasli=1), yusuf_var=False, cay_n=True, cam=(lp(500, 470, u), 1215, lp(1.5, 1.6, u)))
    elif t < b:
        u = (t - a) / (b - a)
        iki_kisi(c, t, 'sabah', nermin=dict(goz='acik', bak=(.9, -.2), agiz='duz'), y_ayakta=dict(x=lp(950, 790, u), y=lp(1520, 1730, u), s=lp(.85, 1.25, u),
                 yuru=1 - yum(ar(u, .85, 1)), bak=(-.7, .2), agiz='gulumse'), cay_y=False, cam=(600, 1190, 1.4))
    else:
        u = t - b
        iki_kisi(c, t, 'sabah', nermin=dict(N, bak=(.7, -.7), agiz='duz' if u < 1 else 'gulumse'),
                 y_ayakta=dict(x=770, y=1740, s=1.28, uzat=.95, bak=(-.8, .4), agiz=konus(t, b + .05, d - .4) or 'gulumse'), cay_y=False,
                 cam=(600, 1160, 1.6))
        # eşleşen kesme: elli yıl önceki aynı an, yavaşça kaybolur
        g = 1 - yum(u / 1.1)
        if g > 0:
            with katman(c, .75 * g):
                iki_kisi(c, t, 'sabah', ani=True, nermin=dict(yasli=0, goz='acik', bak=(.7, -.7), agiz='gulumse'),
                         y_ayakta=dict(x=770, y=1740, s=1.28, yasli=0, uzat=.95, bak=(-.8, .4), agiz='gulumse'), cay_y=False, cam=(600, 1160, 1.6), hava=False)
    vinyet(c, .42)


def s6(c, t, d, k):
    a = k('O günden') - .10
    if t < a:
        u = t
        yakin(c, t, 'nermin', 3.4 + .12 * u, y=H * .47, goz='acik', bak=(.6, -.6), agiz='gulumse', kas_h=.9, yas=cl(u / 1.2) * .7, kirp=kirpma(u, 1.6))
        vinyet(c, .5)
    else:
        u = (t - a) / (d - a)
        saat = ['sabah', 'bulut', 'sonbahar', 'kis', 'sabah'][min(4, int(u * 5))]
        iki_kisi(c, t, saat, nermin=dict(N, goz='kapali' if math.sin(t * 3) > .6 else 'acik'), yusuf=dict(Y, agiz=konus(t, 0, 99, 9) or 'gulumse', cep_papatya=True),
                 y_el='uzat', papatya_masada=True, cam=(560, 1200, 1.5))
        n = int(round(lp(1, 2555, cik(u, 2.2))))
        with kon(c, W / 2, 440, 1):
            yaz(c, f'{n:,}'.replace(',', '.') + '. GÜN', 0, 0, 'siyah', 112, '#FFFFFF', 1, golge=1)
        vinyet(c, .45)


def s7(c, t, d, k):
    a, b = k('Yusuf') - .12, k('Devamı') - .15
    if t < a:
        u = t / a
        iki_kisi(c, t, 'sabah', nermin=dict(N, bak=(.7, -.7)), y_ayakta=dict(x=770, y=1740, s=1.28, papatya_=True, bak=(-.8, .4), agiz='duz'), cay_y=False,
                 cam=(600, 1160, lp(1.5, 1.7, u)))
        vinyet(c, .45)
        with kon(c, W / 2, 440, 1 + .1 * (1 - cl(t / .3))):
            yaz(c, '2.556. GÜN', 0, 0, 'siyah', 118, '#FFD27A', 1, golge=1)
    elif t < b:
        u = t - a
        yakin(c, t, 'yusuf', 3.4 + .25 * u, y=H * .46, goz='acik', bak=(-.45, .1), agiz='duz', kas_h=.3, cep_papatya=True)
        vinyet(c, lp(.5, .75, cl(u / 2)))
    else:
        u = t - b
        yakin(c, t, 'yusuf', 3.9, y=H * .46, goz='acik', bak=(-.45, .1), agiz='duz', kas_h=.3, cep_papatya=True)
        bitis_hg(c, u, 'FİNAL', 'Yarın 18:00’de', 'Takip et, kaçırma')
        vinyet(c, .45)


SAHNELER = [dict(ciz=s0, bas=.05, son=.40), dict(ciz=s1, bas=.20, son=.45, gecis='siyah', gs=.45), dict(ciz=s2, bas=.15, son=.45, gecis='eri', gs=.30),
            dict(ciz=s3, bas=.25, son=.45, gecis='siyah', gs=.5), dict(ciz=s4, bas=.20, son=.45, gecis='beyaz', gs=.45),
            dict(ciz=s5, bas=.15, son=.45, gecis='beyaz', gs=.40), dict(ciz=s6, bas=.15, son=.45, gecis='eri', gs=.30), dict(ciz=s7, bas=.20, son=.20, gecis='eri', gs=.35)]
KUYRUK = 1.5
YOGUNLUK = [(0, 0, .65), (0, 'Çünkü', .45), (1, 0, .35), (1, 'Önce', .30), (1, 'sonra', .25), (2, 0, .30), (2, '“Siz', .10), (2, -.6, .0), (3, 0, .25),
            (3, 'Sabah', .55), (4, 0, .70), (4, '“Günaydın', .60), (5, 0, .55), (5, '“Ben', .80), (6, 0, .60), (6, 'O günden', .85), (7, 0, .55), (7, 'Yusuf', .25),
            (7, 'Devamı', .95), (7, -.1, .8)]
RUZGAR = [(0, 0, .3), (1, 0, .15), (3, 0, .5), (3, 'Sabah', .35), (5, 0, .3), (7, 0, .25)]
EFEKT = [(0, 0, 'gum', .7), (0, 'hatırlamıyor', 'kalp', .8), (1, 'Önce', 'kilit', .5), (1, 'sonra', 'kagit', .5), (2, 0, 'bardak', .4, .4),
         (2, '“Siz', 'kalp', .9), (2, 'hanımefendi', 'gum', .9, .45), (3, 'Sabah', 'marti', .6), (3, 'Sabah', 'dalga', .25), (4, 0, 'ters', .5, -.4),
         (5, '“Ben', 'kalp', .7), (6, 'O günden', 'tik', .4), (6, 'O günden', 'tik', .4, .5), (6, 'O günden', 'tik', .4, 1.0), (6, 'O günden', 'tik', .4, 1.5),
         (7, 0, 'gum', .6), (7, 'Yusuf', 'kalp', .8), (7, 'söyledi', 'kalp', 1.0), (7, 'Devamı', 'ters', .9, -.9)]
