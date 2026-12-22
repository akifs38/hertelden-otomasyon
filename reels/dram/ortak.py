"""Üç bölümün paylaştığı çekimler: peron, yakın plan, zarf masası, bitiş kartı."""
import math

import numpy as np
import skia

from .cizim import *  # noqa: F401,F403
from .cizim import by, cz, dg, rg, yl, kon, kar_renk, lp, cl, katman, egri, isik, yaz, atki, kagit, ar, yum, gen, cik, gir, sek, kar, vinyet, ucusan, kamera
from .kisiler import *  # noqa: F401,F403
from .kisiler import zehra_otur, zehra_bas, zehra_ayakta_arka, sef, sef_bas, kerem, kerem_bas, cocuk, fener_ciz, _sapka
from .mekan import *  # noqa: F401,F403
from .mekan import HAVA, Kam, fon, raylar, istasyon, bank, direk, yerde, golge_yer, isik_yer, atki_yer, vagon, tren_arka, buhar, oda, masa, lamba, zarf, \
    kagit_sayfa, el_yazi, ahsap, saat_ciz


def kirpma(t, tohum=0.0, her=3.1):
    """göz kırpma: 0 açık, 1 kapalı"""
    u = (t + tohum) % her
    return max(0.0, 1 - abs(u - .09) / .09) if u < .18 else 0.0


def bokeh(c, t, hava='kis', tohum=4, sicak=1.0, kay=0.0):
    """yakın plan arkası: bulanık gece + istasyon ışıkları"""
    h = HAVA[hava]
    c.drawRect(skia.Rect(0, 0, W, H), by('#000', 1, shader=dg(0, 0, 0, H, [h['gok'][0], h['duvar_k'], h['duvar'], h['yer'][2]], [0, .3, .62, 1])))
    r = np.random.default_rng(tohum)
    for i in range(15):
        x, y, q = r.random() * 1300 - 110 + kay * (.4 + r.random()), 180 + r.random() * 1150, 46 + 92 * r.random()
        ton = ['#FFC670', '#FFB35A', '#FFE0A6', '#9FB2F0'][int(r.integers(0, 4))]
        c.drawCircle(x, y, q, by(ton, (.10 + .17 * r.random()) * sicak, bulan=5, mod=skia.BlendMode.kScreen))
        c.drawCircle(x, y, q, cz(ton, 3, .16 * sicak, bulan=2))
    isik(c, 980, 700, 800, '#FFB25A', .34 * sicak)


def peron(c, t, kam, hava='kis', g=1.0, zehra=None, atki_z=-2400, atki_gen=112, bank_=True, direk_=True, lamba_g=None, on=None, saat=(17, 40),
          ray=True, faz=0.0, dalga=330, genlik=250, kar_n=170, kar_h=1.0, ruz=45, golge=None, arka=None, tabela=True):
    """istasyon önünde bank; zehra: zehra_otur parametreleri (dict) ya da None. on(c,kam): önde çizilecek ek"""
    h = HAVA[hava]
    fon(c, kam, hava)
    if ray:
        raylar(c, kam, hava, 900)
    if arka:
        arka(c, kam)
    with yerde(c, kam, 0, 420):
        istasyon(c, t, hava, g, *saat, golge=golge, tabela=tabela)
    if g > 0:
        isik_yer(c, kam, -470, 300, 420, .5 * g)
        isik_yer(c, kam, 470, 300, 420, .5 * g)
        isik_yer(c, kam, 0, 120, 700, .45 * g)
    lg = g if lamba_g is None else lamba_g
    if direk_:
        with yerde(c, kam, -430, 70):
            direk(c, lg, t, h['karli'])
        if lg > 0:
            isik_yer(c, kam, -330, 20, 560, .5 * lg)
    golge_yer(c, kam, 0, 0, 340)
    if atki_z is not None and atki_z < -60:
        atki_yer(c, kam, -30, atki_z, genlik, dalga, faz, atki_gen)
    if bank_:
        with yerde(c, kam, 0, 0):
            bank(c, h['karli'])
            if zehra is not None:
                zehra_otur(c, t, **zehra)
    if on:
        on(c, kam)
    if h['karli'] and kar_n:
        kar(c, t + 3, kar_n, ruz, kar_h)


def eller(c, t, z=3.7, y=-268, yasli=1.0, hava='kis', x=0, sicak=1.0, **kw):
    """örgü ören eller yakın plan"""
    bokeh(c, t, hava, sicak=sicak)
    with kon(c, W / 2, H * .43, z):
        c.translate(-x, -y)
        zehra_otur(c, t, yasli, **kw)
    if HAVA[hava]['karli']:
        kar(c, t + 1, 70, 40, .9, .9, 5, 1.6)


def yuz_yakin(c, t, kim='zehra', z=4.6, x=W / 2, y=H * .46, a=0.0, hava='kis', kar_n=70, sicak=1.0, bokeh_t=4, kay=0.0, **kw):
    """yüz yakın planı: kim = zehra / sef / kerem / genc"""
    bokeh(c, t, hava, bokeh_t, sicak, kay)
    nef = math.sin(t * 1.6) * 5
    with kon(c, x, y + nef, z, a):
        if kim == 'zehra':
            with kon(c, 0, 512):
                y0 = kw.pop('yasli', 1.0)
                kw.setdefault('el_bos', True)
                zehra_otur(c, 0, y0, **kw)
        elif kim == 'kerem':
            with kon(c, 0, 626):
                kerem(c, t, yarim=True, **kw)
        else:
            with kon(c, 0, 626):
                sef(c, t, genc=kim == 'genc', yasli=0 if kim == 'genc' else kw.pop('yasli', 1.0), **kw)
    if kar_n:
        kar(c, t + 2, kar_n, 40, .9, .9, 6, 1.7)


def etiket(c, metin, y, p, boy=46, renk='#FFE2B0', ad='egik'):
    """ince çizgili küçük başlık ("40 yıl önce")"""
    if p <= 0:
        return
    g = gen(metin, ad, boy)
    yaz(c, metin, W / 2, y, ad, boy, renk, p, golge=1)
    for m in (-1, 1):
        x = W / 2 + m * (g / 2 + 30)
        c.drawLine(x, y - boy * .3, x + m * 90 * p, y - boy * .3, cz(renk, 3, .8 * p))


def buyuk(c, satirlar, y, t, t0=0.0, boylar=None, renkler=None, a=1.0, ad='siyah'):
    """büyük kanca yazısı"""
    boylar = boylar or [100] * len(satirlar)
    renkler = renkler or ['#FFFFFF'] * len(satirlar)
    for i, (s, b, r) in enumerate(zip(satirlar, boylar, renkler)):
        if i:
            y += b * 1.02
        p = cik((t - t0 - i * .10) / .30) if t0 >= 0 else 1
        if p > 0:
            with kon(c, W / 2, y, 1.12 - .12 * p):
                yaz(c, s, 0, 0, ad, b, r, p * a, golge=1)


def bitis(c, t, satir1, satir2, satir3, renk='#FFFFFF'):
    """bölüm sonu kartı; t: kartın kendi saniyesi"""
    p = yum(t / .45)
    c.drawRect(skia.Rect(0, 0, W, H), by('#070A1C', .80 * p))
    y = 760
    # küçük örgü şerit
    b = lp(0, 620, cik((t - .1) / .7))
    if b > 20:
        xs = np.linspace(W / 2 - b / 2, W / 2 + b / 2, 40)
        atki(c, [(x, y - 170 + 10 * math.sin(x / 60 + t * 1.5)) for x in xs], 62, sutun=7, golge=.5)
    buyuk(c, [satir1], y, t, .15, [132], [renk])
    buyuk(c, [satir2], y + 118, t, .30, [74], ['#FFD08A'], ad='kalin')
    q = cik((t - .55) / .3)
    if q > 0:
        g = gen(satir3, 'sansb', 42) + 96
        n = 1 + .025 * math.sin(t * 6)
        with kon(c, W / 2, y + 262, n * (.9 + .1 * q)):
            c.drawRoundRect(skia.Rect(-g / 2, -56, g / 2, 36), 46, 46, by('#D42A3C', q))
            yaz(c, satir3, 0, 5, 'sansb', 42, '#FFFFFF', q)
