"""Her Gün İlk Kez: üç bölümün paylaştığı mekân, karakterler ve çekimler.
Sahildeki çay bahçesi, Yusuf ve Nermin (yaşlı / genç), masa, ince belli çay bardağı, papatya, defter. Hepsi kodla çizilir."""
import math

import numpy as np
import skia

from .cizim import W, H, by, cz, dg, rg, yl, kon, kar_renk, lp, cl, katman, isik, yaz, ar, yum, gen, cik, gir, vinyet, kar, ucusan, kamera, kagit, egri
from .kisiler import yuz, TEN_G, TEN_Y, cocuk
from .mekan import el_yazi, kagit_sayfa, ahsap
from .ortak import buyuk, etiket, kirpma

UFUK = 780

# ------------------------------------------------------------------ renkler (saat / hava)
SAAT = dict(
    sabah=dict(gok=['#6FA6DC', '#9CC6EA', '#D9E6EE', '#F8E2BE'], deniz=['#9CC4DA', '#4C8DBA', '#265A8A'], tepe=['#A9B6D2', '#8796BC'],
               gunes=(820, 330, '#FFF4D6', .55), yer=['#E9D9BF', '#CDB896', '#A68E70'], korkuluk='#F4F1EA', isik=1.0, ruzgar=.4),
    bulut=dict(gok=['#7D8AA6', '#9AA6BC', '#BFC6D2', '#D8D9DC'], deniz=['#A2B0BE', '#64788E', '#3A4E66'], tepe=['#97A0B4', '#7A849C'],
               gunes=(820, 330, '#F2F2F2', .12), yer=['#D9D2C6', '#BDB4A6', '#958B7E'], korkuluk='#E8E8E6', isik=.4, ruzgar=.7),
    sonbahar=dict(gok=['#6F86B8', '#A3A9C6', '#E6C5A4', '#F6B886'], deniz=['#C9B6A6', '#6D7FA4', '#36507A'], tepe=['#B39AA6', '#93808F'],
                  gunes=(780, 360, '#FFE2B8', .45), yer=['#E3CFB0', '#C9AA84', '#9C7E5E'], korkuluk='#F2EDE4', isik=.8, ruzgar=.9),
    kis=dict(gok=['#8E9CC0', '#B5BFD8', '#DCDFEA', '#EEE9EC'], deniz=['#B8C4D8', '#7088AA', '#40587E'], tepe=['#D8DEEC', '#B7C0D8'],
             gunes=(800, 340, '#FFFFFF', .20), yer=['#F2F2F6', '#D6D9E6', '#AEB4C8'], korkuluk='#FFFFFF', isik=.5, ruzgar=.6),
    aksam=dict(gok=['#30356E', '#7A5A8E', '#E58A72', '#FFC98A'], deniz=['#F0A57E', '#94607E', '#33346A'], tepe=['#6A4E78', '#4E3C66'],
               gunes=(560, 700, '#FFE0A0', .95), yer=['#D9B49A', '#B08A78', '#7E6060'], korkuluk='#F7DCC8', isik=1.0, ruzgar=.3),
    ani=dict(gok=['#B89A80', '#D8B896', '#F0D6B0', '#FBE6C4'], deniz=['#E2C6A2', '#B49478', '#80664E'], tepe=['#C9AE92', '#B09478'],
             gunes=(800, 340, '#FFF0D0', .5), yer=['#F2DFC2', '#D8BE9C', '#A88C6C'], korkuluk='#FFF3DE', isik=1.0, ruzgar=.4),
)


def _ani(c, a=.30):
    """anı görünümü: sıcak süzgeç + kenar ışığı (Kırk Metre'deki gibi)"""
    c.drawRect(skia.Rect(0, 0, W, H), by('#FFB870', a * .5, mod=skia.BlendMode.kSoftLight))
    c.drawRect(skia.Rect(0, 0, W, H), by('#000', a, shader=rg(W / 2, H * .45, 1250, [('#FFE9C0', 0), ('#FFE0B0', .05), ('#7A3E1E', .95)], [0, .5, 1])))


# ------------------------------------------------------------------ sahil, deniz, çay bahçesi
def gok_deniz(c, t, saat='sabah', ufuk=UFUK, kay=0.0):
    S = SAAT[saat]
    c.drawRect(skia.Rect(-300, -300, W + 300, ufuk + 4), by('#000', 1, shader=dg(0, 0, 0, ufuk, S['gok'], [0, .35, .75, 1])))
    gx, gy, gr, ga = S['gunes']
    gx -= kay * .15
    isik(c, gx, gy, 900, gr, ga)
    if saat in ('aksam', 'sabah', 'ani', 'sonbahar'):
        c.drawCircle(gx, gy, 70 if saat == 'aksam' else 54, by(gr, .9 * min(1, ga * 1.4)))
        isik(c, gx, gy, 220, '#FFFFFF', .35 * ga)
    # uzak tepeler (karşı kıyı)
    for i, (renk, h0, tohum) in enumerate(((S['tepe'][0], 70, 3), (S['tepe'][1], 44, 7))):
        r = np.random.default_rng(tohum)
        xs = np.linspace(-300, W + 300, 14)
        ys = ufuk - h0 * (.4 + .6 * r.random(14)) - (30 if i == 0 else 0)
        p = egri([(float(x - kay * (.08 + .05 * i)), float(y)) for x, y in zip(xs, ys)])
        p.lineTo(W + 400, ufuk + 2)
        p.lineTo(-400, ufuk + 2)
        p.close()
        c.drawPath(p, by(renk, .9))
    # deniz
    c.drawRect(skia.Rect(-300, ufuk, W + 300, H), by('#000', 1, shader=dg(0, ufuk, 0, 1150, S['deniz'], [0, .45, 1])))
    r = np.random.default_rng(5)
    for i in range(60):
        d = r.random() ** 1.6
        y = ufuk + 6 + d * 330
        w = (20 + 200 * d) * (.4 + r.random())
        x = (gx + (r.random() - .5) * (120 + 700 * d) + 18 * math.sin(t * 1.2 + i)) - kay * .3 * d
        c.drawRoundRect(skia.Rect(x - w / 2, y - 1.5 - 3 * d, x + w / 2, y + 1.5 + 3 * d), 4, 4,
                        by('#FFF4DC', ga * (.75 - .5 * d) * (.4 + .6 * r.random()), mod=skia.BlendMode.kScreen))
    for j in range(7):
        q = (j + 1) / 7
        y0 = ufuk + 330 * q ** 1.5
        p = skia.Path()
        for k, x in enumerate(np.linspace(-200, W + 200, 40)):
            y = y0 + (2 + 7 * q) * math.sin(x / (60 + 120 * q) + t * (.9 + .4 * q) + j * 1.7)
            (p.moveTo if k == 0 else p.lineTo)(float(x - kay * .3 * q), float(y))
        c.drawPath(p, cz('#FFFFFF', 1 + 2 * q, .10 + .10 * q))


def marti(c, x, y, s, t, faz=0.0, renk='#3A3550'):
    w = math.sin(t * 7.5 + faz)
    with kon(c, x, y, s):
        c.drawPath(yl(f'M -36 {-4 * w:.1f} Q -18 {-22 * w - 6:.1f} 0 0 Q 18 {-22 * w - 6:.1f} 36 {-4 * w:.1f}'), cz(renk, 5))


def martilar(c, t, n=3, a=.8, kay=0.0):
    for i in range(n):
        x = (160 + i * 330 + t * (38 + 9 * i)) % 1400 - 160 - kay * .2
        marti(c, x, 300 + 90 * math.sin(i * 2.3) + 14 * math.sin(t * .8 + i), .7 + .25 * (i % 2), t, i * 1.3, kar_renk('#3A3550', '#FFFFFF', 1 - a))


def korkuluk(c, saat='sabah', y=1010, kay=0.0):
    S = SAAT[saat]
    renk = S['korkuluk']
    c.drawRect(skia.Rect(-300, y + 70, W + 300, y + 100), by('#000', .25, bulan=10))
    off = -(kay * .6) % 130
    for i in range(-3, 12):
        x = i * 130 + off
        c.drawRoundRect(skia.Rect(x - 9, y - 10, x + 9, y + 96), 4, 4, by(renk))
        c.drawRect(skia.Rect(x + 3, y - 10, x + 9, y + 96), by('#000', .18))
    for yy, k in ((y - 6, 16), (y + 40, 9)):
        c.drawRoundRect(skia.Rect(-300, yy - k / 2, W + 300, yy + k / 2), 5, 5, by(renk))
        c.drawRect(skia.Rect(-300, yy + k * .1, W + 300, yy + k / 2), by('#000', .15))


def zemin(c, saat='sabah', y=1100, kay=0.0):
    S = SAAT[saat]
    c.drawRect(skia.Rect(-300, y, W + 300, H + 200), by('#000', 1, shader=dg(0, y, 0, H, S['yer'], [0, .5, 1])))
    vx, vy = W / 2 - kay * .2, UFUK - 120
    for i in range(-10, 11):
        x = W / 2 + i * 210 - kay
        c.drawLine(lp(vx, x, (y - vy) / (H + 200 - vy)), y, x, H + 200, cz('#5A4632', 2, .14))
    for k in range(12):
        q = (k / 12) ** 1.7
        yy = y + (H + 200 - y) * q
        c.drawLine(-300, yy, W + 300, yy, cz('#5A4632', 1.5 + 2 * q, .12))
    kagit(c, skia.Rect(-300, y, W + 300, H + 200), .18, 2.5, 2)


def yapraklar(c, t, a=1.0, renk1='#3F6B3A', renk2='#5E8C4A', sonbahar=False):
    """üstte çınar dalları (ön plan), hafif salınır"""
    if sonbahar:
        renk1, renk2 = '#B4602E', '#D98C3C'
    r = np.random.default_rng(14)
    for kume in ((-40, 120, 1.1), (1110, 90, 1.0), (180, -10, .8), (900, -20, .85)):
        x0, y0, s = kume
        for i in range(26):
            an = r.random() * 6.28
            d = r.random() * 190 * s
            x = x0 + math.cos(an) * d + 10 * math.sin(t * .9 + i)
            y = y0 + math.sin(an) * d * .6 + 6 * math.sin(t * 1.3 + i * .7)
            with kon(c, x, y, (.8 + .7 * r.random()) * s, an * 57 + 8 * math.sin(t + i)):
                c.drawPath(yl('M 0 -46 C 22 -44 40 -24 34 0 C 46 8 40 30 18 34 C 10 48 -10 48 -18 34 C -40 30 -46 8 -34 0 C -40 -24 -22 -44 0 -46 Z'),
                           by(renk1 if i % 3 else renk2, .95 * a))
                c.drawLine(0, -34, 0, 30, cz('#000', 2, .15 * a))


def ampuller(c, t, g=1.0, y0=150):
    """çay bahçesi süs ampulleri"""
    for k in range(2):
        pts = [(x, y0 + 60 * k + 70 * math.sin(math.pi * ((x + 100) % 600) / 600)) for x in np.linspace(-100, W + 100, 60)]
        p = skia.Path()
        p.moveTo(*pts[0])
        for q in pts[1:]:
            p.lineTo(*q)
        c.drawPath(p, cz('#2A2A30', 2.5, .7))
        for i in range(0, 60, 6):
            x, y = pts[i]
            renk = ['#FFD27A', '#FF9E7A', '#FFF0B0'][i // 6 % 3]
            c.drawOval(skia.Rect(x - 9, y + 4, x + 9, y + 28), by(renk, .55 + .45 * g))
            if g > .05:
                isik(c, x, y + 16, 70, renk, .35 * g)


def sahil(c, t, saat='sabah', kay=0.0, yaprak=True, ampul=True, marti_=True, hava=None):
    """çay bahçesinin geniş fonu (ekran koordinatı)"""
    gok_deniz(c, t, saat, kay=kay)
    if marti_ and saat not in ('kis',):
        martilar(c, t, 3, kay=kay)
    korkuluk(c, saat, kay=kay)
    zemin(c, saat, kay=kay)
    if ampul:
        ampuller(c, t, SAAT[saat]['isik'] * (.4 if saat == 'sabah' else 1))
    if yaprak and saat != 'kis':
        yapraklar(c, t, sonbahar=saat == 'sonbahar')


def hava_efekti(c, t, saat):
    if saat == 'kis':
        kar(c, t, 140, 30, .8, .9)
    elif saat == 'sonbahar':
        ucusan(c, t, 22, lambda cc, i: cc.drawPath(yl('M 0 -20 C 14 -12 14 10 0 20 C -14 10 -14 -12 0 -20 Z'), by(['#E08A3C', '#C9562F', '#F0B94E'][i % 3], .95)),
               hiz=170, ruzgar=140)
    elif saat == 'bulut':
        r = np.random.default_rng(2)
        for i in range(110):
            x = (r.random() * 1300 + t * 90) % 1300 - 110
            y = (r.random() * 2100 + t * (900 + 300 * r.random())) % 2100 - 90
            c.drawLine(x, y, x - 10, y + 38, cz('#E8EEF6', 2, .35))


# ------------------------------------------------------------------ eşyalar
def papatya(c, x=0, y=0, s=1.0, a=0.0, sap=120, solgun=0.0):
    """(x, y) çiçeğin merkezi; sap aşağı uzanır"""
    with kon(c, x, y, s, a):
        if sap:
            c.drawPath(yl(f'M 0 10 C 6 {sap*.4:.0f} -4 {sap*.7:.0f} 2 {sap}'), cz('#4E7A3A', 6))
            c.drawPath(yl(f'M 2 {sap*.55:.0f} C 22 {sap*.45:.0f} 30 {sap*.5:.0f} 34 {sap*.42:.0f} C 24 {sap*.6:.0f} 12 {sap*.62:.0f} 2 {sap*.6:.0f} Z'), by('#5E8C44'))
        beyaz = kar_renk('#FFFFFF', '#E8DFC8', solgun)
        for k in range(16):
            an = k * 22.5
            with kon(c, 0, 0, 1, an):
                c.drawPath(yl('M 0 -8 C 7 -16 7 -38 0 -44 C -7 -38 -7 -16 0 -8 Z'), by(beyaz))
                c.drawLine(0, -12, 0, -36, cz('#C9C2B2', 1.2, .5))
        c.drawCircle(0, 0, 13, by('#F2B92E'))
        c.drawCircle(-3, -3, 6, by('#FFE07A', .8))
        for k in range(10):
            an = k * .628
            c.drawCircle(8 * math.cos(an), 8 * math.sin(an), 1.6, by('#C98A1A', .7))


def cay(c, x=0, y=0, s=1.0, dolu=1.0, t=0.0, buhar=1.0, titre=0.0):
    """ince belli çay bardağı tabağıyla; (x, y) tabağın ortası"""
    dx = titre * 3 * math.sin(t * 47)
    with kon(c, x + dx, y, s):
        c.drawOval(skia.Rect(-66, -14, 66, 16), by('#000', .25, bulan=8))
        c.drawOval(skia.Rect(-62, -16, 62, 12), by('#F6F2EA'))
        c.drawOval(skia.Rect(-62, -16, 62, 12), cz('#C9A24A', 3))
        c.drawOval(skia.Rect(-40, -10, 40, 6), cz('#D8D2C6', 2))
        bardak = yl('M -30 -2 C -32 -30 -20 -46 -20 -62 C -20 -80 -34 -96 -34 -120 L 34 -120 C 34 -96 20 -80 20 -62 C 20 -46 32 -30 30 -2 C 14 4 -14 4 -30 -2 Z')
        c.save()
        c.clipPath(bardak, True)
        c.drawRect(skia.Rect(-40, -130, 40, 10), by('#FFFFFF', .22))
        ust = lp(-4, -108, dolu)
        c.drawRect(skia.Rect(-40, ust, 40, 10), by('#000', 1, shader=dg(-30, 0, 30, 0, ['#7A1E0E', '#C2441C', '#E26A2A', '#9A2C12'], [0, .4, .6, 1])))
        c.drawOval(skia.Rect(-33, ust - 4, 33, ust + 5), by('#E8823C', .8))
        c.drawRect(skia.Rect(-26, -118, -16, -4), by('#FFFFFF', .30))
        c.restore()
        c.drawPath(bardak, cz('#FFFFFF', 2.2, .55))
        c.drawOval(skia.Rect(-34, -124, 34, -116), cz('#FFFFFF', 2, .6))
        if buhar > 0:
            for i in range(3):
                q = (t * .5 + i / 3) % 1
                xx = -12 + i * 12 + 8 * math.sin(t * 2 + i * 2 + q * 5)
                c.drawCircle(xx, -126 - 90 * q, 10 + 16 * q, by('#FFFFFF', .22 * buhar * math.sin(math.pi * q), bulan=8))


def kaseket(c, renk='#6E5B47', isikyon=1):
    """kasket (yüz merkezi (0,0), r=56)"""
    tac = yl('M -62 -36 C -70 -92 -20 -112 14 -108 C 52 -104 70 -80 66 -40 C 30 -50 -30 -50 -62 -36 Z')
    c.drawPath(tac, by(renk))
    c.save()
    c.clipPath(tac, True)
    c.drawRect(skia.Rect(-80, -120, 80, -30), by('#000', .8, shader=dg(-70 * isikyon, 0, 70 * isikyon, 0, [('#1E140E', .6), ('#1E140E', 0), ('#FFE0B0', .3)], [0, .55, 1])))
    for k in range(-6, 7):
        c.drawLine(k * 12, -112, k * 13, -36, cz('#3A2C20', 1.5, .25))
    c.restore()
    c.drawPath(yl('M -58 -42 C -30 -54 40 -56 78 -44 C 84 -36 78 -30 66 -30 C 30 -38 -26 -38 -58 -30 Z'), by(kar_renk(renk, '#000000', .35)))
    c.drawPath(yl('M -40 -96 C -10 -106 30 -104 50 -92'), cz('#FFFFFF', 2, .15))


# ------------------------------------------------------------------ karakterler
def yusuf_bas(c, yasli=1.0, genc=False, sapka=True, isikyon=1, **yk):
    """(0,0) yüz merkezi"""
    sac = '#2A1B1E' if genc else kar_renk('#3A2420', '#DAD7DE', yasli)
    c.drawPath(yl('M -58 -30 C -62 6 -56 22 -48 30 L 48 30 C 56 22 62 6 58 -30 C 60 -90 -60 -90 -58 -30 Z'), by(sac))
    ten = TEN_G if genc else kar_renk(TEN_G, TEN_Y, yasli)
    for x in (-56, 56):
        c.drawOval(skia.Rect(x - 9, -14, x + 9, 14), by(kar_renk(ten, '#A85B4C', .25)))
    yk.setdefault('kas', '#2A1B1E' if genc else kar_renk('#3A2420', '#C9C5CF', yasli))
    yuz(c, 56, ten, yasli=0 if genc else yasli, isikyon=isikyon, biyik=sac, **yk)
    if sapka and not genc:
        kaseket(c, isikyon=isikyon)
    elif genc:
        c.drawPath(yl('M -58 -24 C -66 -96 -10 -110 20 -100 C 56 -94 66 -62 58 -20 C 52 -46 40 -56 18 -58 C -8 -50 -30 -48 -46 -54 C -54 -46 -58 -36 -58 -24 Z'), by(sac))
        c.drawPath(yl('M -30 -84 C -6 -98 24 -96 44 -78'), cz('#6A4A3A', 4, .5))
    else:
        c.drawPath(yl('M -56 -26 C -60 -92 60 -92 56 -26 C 46 -50 20 -58 -6 -58 C -30 -58 -46 -46 -56 -26 Z'), by(sac))


def nermin_bas(c, yasli=1.0, isikyon=1, gozluk=None, **yk):
    sac = kar_renk('#3E241E', '#E6E2E8', yasli)
    ten = kar_renk(TEN_G, TEN_Y, yasli)
    if yasli > .5:
        c.drawCircle(0, -78, 34, by(kar_renk(sac, '#000000', .12)))       # topuz
        c.drawPath(yl('M -24 -96 C -8 -110 10 -110 24 -96'), cz(kar_renk(sac, '#FFFFFF', .4), 2, .6))
        c.drawPath(yl('M -60 -24 C -66 -84 66 -84 60 -24 C 62 10 54 30 44 40 L -44 40 C -54 30 -62 10 -60 -24 Z'), by(sac))
    else:
        c.drawPath(yl('M -64 -24 C -70 -92 70 -92 64 -24 C 70 40 74 90 82 128 C 30 146 -30 146 -82 128 C -74 90 -70 40 -64 -24 Z'), by(sac))
    for x in (-55, 55):
        c.drawCircle(x, 14, 5, by('#F4ECE0'))
    yk.setdefault('kas', kar_renk('#4A2F25', '#B2A8B0', yasli))
    yk.setdefault('allik', .65)
    yuz(c, 56, ten, yasli=yasli, isikyon=isikyon, gozluk=(yasli > .5) if gozluk is None else gozluk, **yk)
    c.drawPath(yl('M -56 -18 C -54 -64 -14 -78 18 -70 C 46 -62 58 -42 56 -16 C 46 -40 26 -50 4 -50 C -6 -40 -30 -36 -56 -18 Z'), by(sac))
    c.drawPath(yl('M -40 -52 C -24 -66 0 -70 24 -64'), cz(kar_renk(sac, '#FFFFFF', .35), 2.4, .6))
    if yasli <= .5:
        c.drawPath(yl('M -58 -40 C -30 -66 30 -66 58 -40'), cz('#E36A6A', 8, .95))   # saç bandı


RENK = dict(nermin=dict(hirka='#7C3E5E', bluz='#F3E7DA', genc_hirka='#D9774A'), yusuf=dict(ceket='#6A5644', gomlek='#B9CFE4', genc_ceket='#4C5E8A'))


def oturan_ust(c, t, kim='nermin', yasli=1.0, bas_a=0.0, bas_y=0.0, isikyon=1, cep_papatya=False, **yk):
    """masada oturan, belden yukarı (önden). (0,0) = bel ortası (masanın arka kenarı). Kollar oturan_el ile."""
    nef = math.sin(t * 1.6 + (0 if kim == 'nermin' else 1.3)) * 2.2
    genc = yasli <= .5
    if kim == 'nermin':
        ust_renk = RENK['nermin']['genc_hirka' if genc else 'hirka']
        ic = RENK['nermin']['bluz']
    else:
        ust_renk = RENK['yusuf']['genc_ceket' if genc else 'ceket']
        ic = RENK['yusuf']['gomlek']
    ten = TEN_G if genc else kar_renk(TEN_G, TEN_Y, yasli)
    with kon(c, 0, nef * .4):
        c.drawPath(yl('M -24 -300 L 24 -300 L 27 -246 C 10 -232 -10 -232 -27 -246 Z'), by(kar_renk(ten, '#7A3B46', .28)))
        g = yl('M -64 -258 C -118 -244 -142 -190 -146 -116 C -148 -64 -140 -24 -132 10 L 132 10 C 140 -24 148 -64 146 -116 C 142 -190 118 -244 64 -258 Z')
        c.drawPath(g, by(ust_renk))
        c.save()
        c.clipPath(g, True)
        c.drawRect(skia.Rect(-160, -270, 160, 20), by('#000', .85, shader=dg(-140 * isikyon, 0, 140 * isikyon, 0, [('#140C1E', .75), ('#140C1E', 0), ('#FFD8A8', .38)], [0, .55, 1])))
        # iç giysi (V yaka)
        c.drawPath(yl('M -46 -262 L 46 -262 L 18 -150 L 0 -120 L -18 -150 Z'), by(ic))
        if kim == 'yusuf':
            c.drawPath(yl('M -30 -262 L 0 -226 L 30 -262 L 20 -270 L 0 -246 L -20 -270 Z'), by(kar_renk(ic, '#FFFFFF', .5)))
            c.drawPath(yl('M -6 -226 L 6 -226 L 9 -150 L 0 -136 L -9 -150 Z'), by('#7A2F2F' if not genc else '#2F3E6A'))
            for m in (-1, 1):
                with kon(c, 0, 0, 1, sx=m):
                    c.drawPath(yl('M 22 -150 L 50 -262 L 76 -246 C 70 -200 56 -170 22 -110 Z'), by(kar_renk(ust_renk, '#FFFFFF', .10)))
                    c.drawPath(yl('M 22 -150 L 50 -262 L 76 -246 C 70 -200 56 -170 22 -110 Z'), cz('#1A120C', 2.5, .4))
            # göğüs cebi
            c.drawRect(skia.Rect(52, -182, 112, -176), by('#1A120C', .5))
            for k in range(-6, 7):
                c.drawLine(k * 24, -260, k * 26, 10, cz('#1A120C', 1.4, .12))
        else:
            for m in (-1, 1):
                with kon(c, 0, 0, 1, sx=m):
                    c.drawPath(yl('M 14 -150 L 46 -262 C 66 -256 72 -246 72 -238 C 54 -190 34 -150 14 -100 Z'), by(kar_renk(ust_renk, '#000000', .15)))
            for k in range(13):
                x = -140 + k * 23
                c.drawPath(yl(f'M {x} -256 C {x*1.04:.0f} -170 {x*1.04:.0f} -90 {x} 10'), cz('#140C1E', 2, .16))
            c.drawCircle(0, -150, 9, by('#F3D27A'))
            c.drawCircle(-2, -152, 3, by('#FFFFFF', .8))
        c.restore()
        if kim == 'yusuf' and cep_papatya:
            papatya(c, 84, -206, .55, 12, sap=0)
        # üst kollar (omuzdan dirseğe)
        for m in (-1, 1):
            with kon(c, 0, 0, 1, sx=m):
                c.drawPath(yl('M 112 -228 C 136 -186 142 -110 140 -40'), cz(kar_renk(ust_renk, '#000000', .30), 46))
                c.drawPath(yl('M 112 -228 C 136 -186 142 -110 140 -40'), cz(kar_renk(ust_renk, '#000000', .06), 40))
                c.drawPath(yl('M 122 -222 C 144 -182 150 -116 148 -60'), cz('#FFFFFF', 4, .10, bulan=2))
        with kon(c, 0, -322 + bas_y + nef * .5, 1, bas_a):
            if kim == 'nermin':
                nermin_bas(c, yasli, isikyon, **yk)
            else:
                yusuf_bas(c, yasli, genc=genc, isikyon=isikyon, **yk)


def oturan_el(c, t, kim='nermin', yasli=1.0, poz='masa', p=1.0, nesne=None):
    """masanın üstündeki önkollar ve eller. poz: masa / cay (bardağı tutar) / uzat (karşıya uzanır) / yaz (kalem)"""
    genc = yasli <= .5
    ust_renk = RENK[kim]['genc_hirka' if (kim == 'nermin' and genc) else 'hirka'] if kim == 'nermin' else RENK['yusuf']['genc_ceket' if genc else 'ceket']
    ten = TEN_G if genc else kar_renk(TEN_G, TEN_Y, yasli)
    nef = math.sin(t * 1.6 + (0 if kim == 'nermin' else 1.3)) * 2.2
    for m in (-1, 1):
        with kon(c, 0, nef * .3, 1, sx=m):
            dirsek = (150, -40)
            if poz == 'cay':
                el = (30, 54)
            elif poz == 'uzat' and m == (1 if kim == 'nermin' else -1):
                el = (lp(64, 300, p), lp(48, 40, p))
            else:
                el = (64, 48)
            c.drawPath(yl(f'M {dirsek[0]} {dirsek[1]} C {dirsek[0]+10} 0 {el[0]+70} {el[1]-4} {el[0]+20} {el[1]}'), cz(kar_renk(ust_renk, '#000000', .25), 50))
            c.drawPath(yl(f'M {dirsek[0]} {dirsek[1]} C {dirsek[0]+10} 0 {el[0]+70} {el[1]-4} {el[0]+20} {el[1]}'), cz(ust_renk, 44))
            c.drawPath(yl(f'M {el[0]+6} {el[1]-22} C {el[0]-16} {el[1]-22} {el[0]-26} {el[1]-6} {el[0]-22} {el[1]+10} C {el[0]-14} {el[1]+24} {el[0]+10} {el[1]+22} {el[0]+22} {el[1]+10} Z'),
                       by(ten))
            c.drawPath(yl(f'M {el[0]-20} {el[1]-4} C {el[0]-10} {el[1]} {el[0]} {el[1]} {el[0]+8} {el[1]-2}'), cz('#A8604F', 2, .5))
    if nesne:
        nesne(c)


def masa_on(c, x=540, y=1430, s=1.0, ortu='#C83A3A', icerik=None):
    """yuvarlak çay bahçesi masası, kareli örtü. (x, y) = masa üstünün ortası. icerik(c): masa üstüne konanlar (yerel)"""
    with kon(c, x, y, s):
        c.drawOval(skia.Rect(-330, 120, 330, 230), by('#000', .28, bulan=26))
        # örtünün sarkan kısmı
        etek = yl('M -318 0 C -322 80 -312 170 -300 236 C -150 262 150 262 300 236 C 312 170 322 80 318 0 Z')
        c.drawPath(etek, by('#F8F2EA'))
        c.save()
        c.clipPath(etek, True)
        for k in range(-12, 13):
            if k % 2 == 0:
                c.drawRect(skia.Rect(k * 27 - 13, -10, k * 27 + 13, 280), by(ortu, .55))
        for j in range(10):
            if j % 2 == 0:
                c.drawRect(skia.Rect(-340, j * 27, 340, j * 27 + 27), by(ortu, .55))
        for k in range(-5, 6):
            c.drawPath(yl(f'M {k*60} 20 C {k*60+10} 120 {k*60-6} 180 {k*62} 250'), cz('#5A1A1A', 10, .12, bulan=6))
        c.drawRect(skia.Rect(-340, -10, 340, 280), by('#000', .6, shader=dg(-320, 0, 320, 0, [('#2A0A14', .5), ('#2A0A14', 0), ('#2A0A14', .5)], [0, .5, 1])))
        c.restore()
        # üst yüzey
        ust = skia.Path()
        ust.addOval(skia.Rect(-320, -74, 320, 74))
        c.drawPath(ust, by('#FBF6EE'))
        c.save()
        c.clipPath(ust, True)
        for k in range(-12, 13):
            if k % 2 == 0:
                c.drawRect(skia.Rect(k * 27 - 13, -80, k * 27 + 13, 80), by(ortu, .5))
        for j in range(-6, 7):
            if j % 2 == 0:
                c.drawRect(skia.Rect(-340, j * 12 - 6, 340, j * 12 + 6), by(ortu, .5))
        c.drawRect(skia.Rect(-330, -80, 330, 80), by('#000', .5, shader=rg(-60, -40, 380, [('#FFFFFF', .35), ('#FFFFFF', 0), ('#2A0A14', .25)], [0, .5, 1])))
        c.restore()
        c.drawOval(skia.Rect(-320, -74, 320, 74), cz('#8A2020', 2, .3))
        if icerik:
            icerik(c)


def sandalye_arka(c, x, y, s=1.0):
    """ahşap sandalye arkalığı, (x, y) oturağın arka ortası"""
    with kon(c, x, y, s):
        for xx in (-120, 120):
            c.drawRoundRect(skia.Rect(xx - 13, -330, xx + 13, 60), 8, 8, by('#7A4B2E'))
        c.drawRoundRect(skia.Rect(-132, -340, 132, -300), 14, 14, by('#8E5A36'))
        for xx in (-60, 0, 60):
            c.drawRoundRect(skia.Rect(xx - 9, -300, xx + 9, -120), 5, 5, by('#7A4B2E'))
        c.drawRoundRect(skia.Rect(-132, -130, 132, -104), 10, 10, by('#8E5A36'))
        c.drawRect(skia.Rect(-140, -340, 140, 60), by('#000', .25, shader=dg(-140, 0, 140, 0, [('#000', .4), ('#000', 0), ('#000', .3)])))


def yusuf_ayakta(c, t, yasli=1.0, yuru=0.0, faz=0.0, papatya_=True, uzat=0.0, sapka_kaldir=0.0, bas_a=0.0, isikyon=1, **yk):
    """ayakta Yusuf (önden). (0,0) ayak ortası. yuru: yürüme hareketi 0-1. uzat: papatyayı uzatma 0-1"""
    genc = yasli <= .5
    ceket = RENK['yusuf']['genc_ceket' if genc else 'ceket']
    ten = TEN_G if genc else kar_renk(TEN_G, TEN_Y, yasli)
    zip_ = abs(math.sin(t * 5.2 + faz)) * 10 * yuru
    nef = math.sin(t * 1.5) * 2
    with kon(c, 0, -zip_):
        for m in (-1, 1):
            d = math.sin(t * 5.2 + faz + (0 if m > 0 else math.pi)) * yuru
            boy = 1 - .06 * max(0, d)
            with kon(c, 40 * m, -210, 1, 0, 1):
                c.drawPath(yl(f'M -27 0 L -24 {196*boy:.0f} C -30 {216*boy:.0f} 30 {216*boy:.0f} 24 {196*boy:.0f} L 27 0 Z'), by('#4A4652'))
                c.drawPath(yl(f'M -28 {176*boy:.0f} L -28 {200*boy:.0f} C -34 {214*boy:.0f} 34 {214*boy:.0f} 29 {200*boy:.0f} L 28 {176*boy:.0f} Z'), by('#3A2418'))
        with kon(c, 0, nef * .4):
            # sol kol (ekranda sol)
            sal = math.sin(t * 5.2 + faz) * 8 * yuru
            c.drawPath(yl(f'M -104 -470 C -138 -420 -146 -340 {-136+sal:.0f} -262'), cz(kar_renk(ceket, '#000000', .28), 54))
            c.drawCircle(-135 + sal, -238, 21, by(ten))
            g = yl('M -62 -552 C -112 -536 -134 -486 -132 -420 C -130 -320 -134 -230 -140 -170 C -60 -150 60 -150 140 -170 C 134 -230 130 -320 132 -420 C 134 -486 112 -536 62 -552 Z')
            c.drawPath(g, by(ceket))
            c.save()
            c.clipPath(g, True)
            c.drawRect(skia.Rect(-150, -560, 150, -140), by('#000', .9, shader=dg(-140 * isikyon, 0, 140 * isikyon, 0, [('#140C08', .8), ('#140C08', 0), ('#FFD8A8', .40)], [0, .55, 1])))
            c.drawPath(yl('M -40 -556 L 40 -556 L 12 -420 L 0 -400 L -12 -420 Z'), by(RENK['yusuf']['gomlek']))
            c.drawPath(yl('M -6 -520 L 6 -520 L 9 -420 L 0 -404 L -9 -420 Z'), by('#7A2F2F' if not genc else '#2F3E6A'))
            for m in (-1, 1):
                with kon(c, 0, 0, 1, sx=m):
                    c.drawPath(yl('M 12 -420 L 44 -556 L 74 -540 C 70 -490 56 -460 14 -380 Z'), by(kar_renk(ceket, '#FFFFFF', .10)))
            for y in (-360, -290, -220):
                c.drawCircle(-6, y, 7, by('#2A1C14'))
            for k in range(-6, 7):
                c.drawLine(k * 24, -556, k * 26, -150, cz('#1A120C', 1.4, .12))
            c.drawRect(skia.Rect(52, -470, 112, -464), by('#1A120C', .5))
            c.restore()
            # sağ kol: papatyayı tutar / uzatır
            if papatya_ or uzat > 0:
                ex, ey = lp(110, -40, uzat), lp(-300, -420, uzat)
                c.drawPath(yl(f'M 104 -470 C 150 -430 {ex+60:.0f} {ey+40:.0f} {ex:.0f} {ey:.0f}'), cz(kar_renk(ceket, '#000000', .1), 54))
                c.drawCircle(ex, ey, 21, by(ten))
                if papatya_:
                    papatya(c, ex - 8, ey - 70, .9, lp(-10, -25, uzat), sap=80)
                    c.drawCircle(ex, ey, 21, by(ten))
                    c.drawPath(yl(f'M {ex-14} {ey-8} C {ex-6} {ey-14} {ex+6} {ey-14} {ex+14} {ey-8}'), cz('#A8604F', 2, .6))
            elif sapka_kaldir > 0:
                ex, ey = lp(130, 150, sapka_kaldir), lp(-262, -560, sapka_kaldir)
                c.drawPath(yl(f'M 104 -470 C 150 -470 {ex+40:.0f} {ey+60:.0f} {ex:.0f} {ey:.0f}'), cz(ceket, 54))
                c.drawCircle(ex, ey, 21, by(ten))
                if sapka_kaldir >= .3 and not genc:
                    with kon(c, ex + 10, ey + 30, .95, -12):
                        kaseket(c)
            else:
                c.drawPath(yl('M 104 -470 C 140 -420 146 -340 132 -262'), cz(ceket, 54))
                c.drawCircle(131, -238, 21, by(ten))
            c.drawPath(yl('M -26 -600 L 26 -600 L 28 -552 C 10 -540 -10 -540 -28 -552 Z'), by(kar_renk(ten, '#7A3B46', .3)))
            with kon(c, 0, -626 + nef * .4, 1, bas_a):
                yusuf_bas(c, yasli, genc=genc, sapka=sapka_kaldir < .3, isikyon=isikyon, **yk)


# ------------------------------------------------------------------ hazır çekimler
def iki_kisi(c, t, saat='sabah', kay=0.0, nermin=None, yusuf=None, n_el='cay', y_el='masa', yusuf_var=True, masa_ic=None, y_ayakta=None,
             n_x=330, y_x=750, masa_y=1430, papatya_masada=False, cay_n=True, cay_y=True, kisi_s=1.0, ani=False, hava=True, cam=(540, 1215, 1.42),
             on_plan=True):
    """masa başında ikisi. nermin / yusuf: oturan_ust parametreleri. y_ayakta: yusuf_ayakta parametreleri (ayakta, masanın yanında)"""
    nermin = dict(nermin or {})
    yusuf = dict(yusuf or {})
    titre = nermin.pop('_titre', 0)
    c.save()
    kamera(c, *cam)
    sahil(c, t, 'ani' if ani else saat, kay, yaprak=False, ampul=False)
    oy = masa_y - 30
    sandalye_arka(c, n_x - kay * .9, oy + 80, .95 * kisi_s)
    if yusuf_var and not y_ayakta:
        sandalye_arka(c, y_x - kay * .9, oy + 80, .95 * kisi_s)
    with kon(c, n_x - kay * .9, oy, kisi_s):
        oturan_ust(c, t, 'nermin', **nermin)
    if yusuf_var and not y_ayakta:
        with kon(c, y_x - kay * .9, oy, kisi_s):
            oturan_ust(c, t + 1.1, 'yusuf', **yusuf)
    if y_ayakta is not None:
        ya = dict(y_ayakta)
        x, y, s = ya.pop('x', 760), ya.pop('y', 1700), ya.pop('s', 1.25)
        with kon(c, x - kay * .9, y, s):
            yusuf_ayakta(c, t, **ya)

    def ust(cc):
        if cay_n:
            cay(cc, (n_x - 540 + 4) if n_el == 'cay' else -150, 34 if n_el == 'cay' else 10, .9, t=t, titre=titre)
        if cay_y and yusuf_var and not y_ayakta:
            cay(cc, 150, 14, .9, t=t + .7)
        if papatya_masada:
            papatya(cc, 0, -4, .75, 80, sap=110)
        if masa_ic:
            masa_ic(cc)
    masa_on(c, 540 - kay * .95, masa_y, 1.0, icerik=ust)
    nk = {k: v for k, v in nermin.items() if k == 'yasli'}
    with kon(c, n_x - kay * .9, oy, kisi_s):
        oturan_el(c, t, 'nermin', poz=n_el, **nk)
    if yusuf_var and not y_ayakta:
        yk = {k: v for k, v in yusuf.items() if k == 'yasli'}
        with kon(c, y_x - kay * .9, oy, kisi_s):
            oturan_el(c, t, 'yusuf', poz=y_el, **yk)
    c.restore()
    if on_plan:
        s_ = 'ani' if ani else saat
        ampuller(c, t, SAAT[s_]['isik'] * (.4 if s_ == 'sabah' else 1), 110)
        if s_ != 'kis':
            yapraklar(c, t, sonbahar=s_ == 'sonbahar')
    if hava:
        hava_efekti(c, t, saat)
    if ani:
        _ani(c)


def bokeh_sahil(c, t, saat='sabah', kay=0.0, a=1.0):
    """yakın planların arkası: bulanık deniz ve ışıklar"""
    S = SAAT[saat]
    c.drawRect(skia.Rect(0, 0, W, H), by('#000', 1, shader=dg(0, 0, 0, H, [S['gok'][1], S['gok'][3], S['deniz'][0], S['deniz'][1], S['yer'][1]], [0, .32, .40, .62, 1])))
    gx, gy, gr, ga = S['gunes']
    isik(c, gx - kay * .2, gy + 200, 900, gr, ga * .9)
    r = np.random.default_rng(4)
    for i in range(18):
        x, y, q = r.random() * 1300 - 110 + kay * (.4 + r.random()), 600 + r.random() * 600, 30 + 80 * r.random()
        ton = ['#FFF2D0', '#FFE0A6', '#CFE6FF', '#FFFFFF'][int(r.integers(0, 4))]
        c.drawCircle(x + 10 * math.sin(t * .6 + i), y, q, by(ton, (.10 + .2 * r.random()) * a, bulan=6, mod=skia.BlendMode.kScreen))
    for i in range(10):
        x, y, q = r.random() * 1300 - 110, 80 + r.random() * 300, 40 + 60 * r.random()
        c.drawCircle(x, y, q, by('#FFD27A', .15 * S['isik'], bulan=12, mod=skia.BlendMode.kScreen))
    c.drawRect(skia.Rect(0, 1380, W, H), by('#000', .9, shader=dg(0, 1380, 0, H, [(S['yer'][0], 0), (S['yer'][2], .9)])))


def bokeh_ic(c, t, gece=False, kay=0.0):
    """ev içi (mutfak / oda) bulanık arka plan"""
    if gece:
        c.drawRect(skia.Rect(0, 0, W, H), by('#000', 1, shader=dg(0, 0, 0, H, ['#0B1030', '#18204A', '#202A58', '#121838'])))
        isik(c, 820, 520, 700, '#8FA6E8', .35)
        isik(c, 200, 1300, 700, '#FFB060', .25)
    else:
        c.drawRect(skia.Rect(0, 0, W, H), by('#000', 1, shader=dg(0, 0, 0, H, ['#E7D9C4', '#D7C4AA', '#B89C82', '#8E765E'])))
        for i in range(9):
            for j in range(14):
                c.drawRect(skia.Rect(i * 130 - 30 - kay * .3, j * 130 - 30, i * 130 + 96 - kay * .3, j * 130 + 96), by('#FFFFFF', .10, bulan=4))
        isik(c, 820, 500, 900, '#FFF2D8', .55)
    r = np.random.default_rng(8)
    for i in range(12):
        x, y, q = r.random() * 1300 - 110, 200 + r.random() * 1200, 40 + 90 * r.random()
        c.drawCircle(x - kay * (.3 + .5 * r.random()), y, q, by('#FFE6B8' if not gece else '#9FB2F0', (.08 + .14 * r.random()), bulan=8, mod=skia.BlendMode.kScreen))


def yakin(c, t, kim='nermin', z=3.0, x=W / 2, y=H * .44, a=0.0, arka='sahil', saat='sabah', kay=0.0, ani=False, el=None, **kw):
    """yüz yakın planı; kim: nermin / yusuf. kw: oturan_ust parametreleri"""
    if arka == 'sahil':
        bokeh_sahil(c, t, 'ani' if ani else saat, kay)
    elif arka == 'ic':
        bokeh_ic(c, t, False, kay)
    elif arka == 'gece':
        bokeh_ic(c, t, True, kay)
    nef = math.sin(t * 1.4) * 4
    with kon(c, x, y + nef, z, a):
        with kon(c, 0, 322):
            oturan_ust(c, t, kim, **kw)
            if el:
                oturan_el(c, t, kim, poz=el, yasli=kw.get('yasli', 1.0))
    if ani:
        _ani(c)


def konus(t, bas, bit, hiz=14):
    """konuşurken ağız"""
    return 'konus' if (bas <= t < bit and math.sin((t - bas) * hiz) > -.15) else None


def sayac_yazi(c, metin, y, t, t0, renk='#FFFFFF', boy=120, alt=None):
    p = cik((t - t0) / .3)
    if p <= 0:
        return
    with kon(c, W / 2, y, 1.1 - .1 * p):
        yaz(c, metin, 0, 0, 'siyah', boy, renk, p, golge=1)
        if alt:
            yaz(c, alt, 0, boy * .62, 'kalin', boy * .42, '#FFE7B0', p, golge=1, aralik=3)


def defter(c, t, satirlar, yeni=None, p=0.0, y=0, gun='2.555. gün', eski=.4):
    """açık defter yakın; satirlar: önceki el yazısı satırları, yeni: yazılmakta olan satır (p 0-1)"""
    ahsap(c, skia.Rect(-200, -200, 1300, 2200), '#6B4A34', 'yatay', 12, 6)
    isik(c, 760, 500, 1100, '#FFE2B0', .45)
    with kon(c, 90, 330 + y, 1, -2):
        c.drawRoundRect(skia.Rect(-30, -26, 930, 1290), 22, 22, by('#5A2E22'))
        c.drawRoundRect(skia.Rect(-30, -26, 930, 1290), 22, 22, by('#000', .35, bulan=30))
        kagit_sayfa(c, 900, 1260, satir=86, ust=180, eski=eski)
        c.drawLine(0, 0, 0, 1260, cz('#3A1C16', 10, .5))
        yaz(c, gun, 840, 110, 'el', 64, '#7A2F2F', .9, hiza='sag')
        yy = 260
        for s in satirlar:
            yaz(c, s, 120, yy, 'el', 58, '#2B2A5C', .82, hiza='sol')
            yy += 86
        if yeni:
            el_yazi(c, yeni, 120, yy + 10, 76, p)
        papatya(c, 770, 1130, .8, -30, sap=0, solgun=.6)


def bitis_hg(c, t, satir1, satir2, satir3):
    """bölüm sonu kartı (papatyalı)"""
    p = yum(t / .45)
    c.drawRect(skia.Rect(0, 0, W, H), by('#0A0E20', .80 * p))
    y = 760
    for i, (dx, an) in enumerate(((-150, -14), (0, 0), (150, 14))):
        q = cik((t - .1 - i * .1) / .5)
        if q > 0:
            papatya(c, W / 2 + dx, y - 210 + 20 * (1 - q), .9 * q, an + 4 * math.sin(t * 2 + i), sap=0)
    buyuk(c, [satir1], y, t, .15, [132], ['#FFFFFF'])
    buyuk(c, [satir2], y + 118, t, .30, [74], ['#FFD08A'], ad='kalin')
    q = cik((t - .55) / .3)
    if q > 0:
        g = gen(satir3, 'sansb', 42) + 96
        n = 1 + .025 * math.sin(t * 6)
        with kon(c, W / 2, y + 262, n * (.9 + .1 * q)):
            c.drawRoundRect(skia.Rect(-g / 2, -56, g / 2, 36), 46, 46, by('#E0A51E', q))
            yaz(c, satir3, 0, 5, 'sansb', 42, '#1A1206', q)


def el_papatya(c, t, x=540, y=1020, s=1.0, a=0.0, kol='#6A5644'):
    """papatyayı tutan el, yakın"""
    ten = kar_renk(TEN_G, TEN_Y, 1)
    with kon(c, x, y, s, a):
        papatya(c, 0, -330, 3.0, 0, sap=210)
        c.drawPath(yl('M -150 420 C -140 300 -110 230 -84 200 L 96 200 C 126 236 150 320 156 420 Z'), by(kol))
        c.drawPath(yl('M -150 420 C -140 300 -110 230 -84 200 L 96 200 C 126 236 150 320 156 420 Z'), by('#000', .4, shader=dg(-150, 0, 150, 0, [('#000', .5), ('#000', 0), ('#FFD8A8', .3)])))
        c.drawRoundRect(skia.Rect(-92, 170, 104, 214), 18, 18, by('#B9CFE4'))
        c.drawPath(yl('M -78 182 C -96 120 -80 40 -30 26 C 10 14 70 24 88 70 C 104 112 98 160 84 186 Z'), by(ten))
        for i in range(4):
            yy = 52 + i * 30
            c.drawPath(yl(f'M -60 {yy} C -20 {yy-12} 40 {yy-12} 80 {yy+4}'), cz('#A8604F', 3, .45))
        c.drawPath(yl('M -40 40 C -64 0 -40 -36 -6 -30 C 14 -26 18 -4 6 14'), by(ten))
        c.drawPath(yl('M -40 40 C -64 0 -40 -36 -6 -30 C 14 -26 18 -4 6 14'), cz('#A8604F', 2.5, .5))
        c.drawRect(skia.Rect(-120, 120, 140, 420), by('#000', .3, shader=dg(0, 160, 0, 420, [('#000', 0), ('#000', .5)])))


def anahtar(c, x, y, s=1.0, a=0.0, alfa=1.0):
    with kon(c, x, y, s, a):
        with katman(c, alfa):
            c.drawCircle(0, 0, 54, cz('#C9A24A', 16))
            c.drawCircle(0, 0, 54, cz('#FFE7A0', 3, .5))
            c.drawRoundRect(skia.Rect(40, -12, 240, 12), 6, 6, by('#C9A24A'))
            for xx in (170, 200, 226):
                c.drawRect(skia.Rect(xx, 8, xx + 14, 34 + (xx % 3) * 8), by('#C9A24A'))
            c.drawLine(50, -6, 236, -6, cz('#FFF2C0', 3, .5))


def cerceve(c, x, y, s, a, ic, alt=None, sepya=1.0, gw=520, gh=600):
    """polaroid / fotoğraf çerçevesi; ic(c): (0,0)-(gw,gh) içine çizer"""
    with kon(c, x, y, s, a):
        c.drawRect(skia.Rect(-gw / 2 - 30 + 10, -gh / 2 - 30 + 16, gw / 2 + 30 + 10, gh / 2 + 140 + 16), by('#000', .45, bulan=24))
        c.drawRect(skia.Rect(-gw / 2 - 30, -gh / 2 - 30, gw / 2 + 30, gh / 2 + 140), by('#F7F1E6'))
        c.save()
        c.clipRect(skia.Rect(-gw / 2, -gh / 2, gw / 2, gh / 2), True)
        c.translate(-gw / 2, -gh / 2)
        ic(c)
        if sepya:
            c.drawRect(skia.Rect(0, 0, gw, gh), by('#C08A50', .35 * sepya, mod=skia.BlendMode.kColor))
            c.drawRect(skia.Rect(0, 0, gw, gh), by('#FFE2B0', .20 * sepya, mod=skia.BlendMode.kSoftLight))
        c.restore()
        if alt:
            yaz(c, alt, 0, gh / 2 + 92, 'el', 64, '#3A2C4A', .9)


def portre(c, kimler, gw=520, gh=600, t=0.0, arka=None):
    """çerçeve içi: genç çift ya da çocuklar. kimler: 'cift' / 'cocuklar' / 'papatya'"""
    c.drawRect(skia.Rect(0, 0, gw, gh), by('#000', 1, shader=dg(0, 0, 0, gh, arka or ['#BFD6E8', '#E8D9BC', '#C9B08A'])))
    if kimler == 'cift':
        with kon(c, gw * .33, gh + 40, .62):
            oturan_ust(c, 0, 'nermin', yasli=0, goz='acik', bak=(.6, 0), agiz='gulumse')
        with kon(c, gw * .68, gh + 40, .62):
            oturan_ust(c, 0, 'yusuf', yasli=0, goz='acik', bak=(-.6, 0), agiz='gulumse')
        for i in range(30):
            r_ = (i * 37) % 100 / 100
            c.drawCircle(gw * ((i * 53) % 100 / 100), gh * r_ * .7, 6, by(['#FFFFFF', '#FFD0D8', '#FFE7A0'][i % 3], .9))
    elif kimler == 'cocuklar':
        c.drawRect(skia.Rect(0, gh * .72, gw, gh), by('#8DB46A'))
        for x, s_, m in ((gw * .32, .55, '#E8B04A'), (gw * .68, .48, '#6FA0D8')):
            with kon(c, x, gh * .97, s_):
                cocuk(c, t, mont=m, atkili=False, goz='kapali', kosu=.0)
    else:
        c.drawRect(skia.Rect(0, 0, gw, gh), by('#000', 1, shader=dg(0, 0, 0, gh, ['#E8E2D2', '#D8CBB0'])))
        papatya(c, gw / 2, gh * .42, 2.2, -10, sap=140)


def ceket_cebi(c, t, papatya_p=1.0, not_p=1.0, el_p=0.0, gece=True):
    """askıdaki ceketin cebi, yakın. papatya_p / not_p: cebe girme oranı (0 dışarıda, 1 içeride). el_p: elin görünürlüğü"""
    renk = RENK['yusuf']['ceket']
    c.drawRect(skia.Rect(0, 0, W, H), by(renk))
    for k in range(-20, 30):
        c.drawLine(k * 46, -100, k * 46 + 160, H + 100, cz('#2A1E14', 3, .18))
        c.drawLine(k * 46 + 20, -100, k * 46 + 180, H + 100, cz('#C9A880', 2, .08))
    kagit(c, skia.Rect(0, 0, W, H), .25, 2.0, 1)
    cep = skia.Rect(250, 980, 830, 1380)
    # cebin içi (arkası) ve dışarı uzanan eşyalar
    if not_p is not None and not_p < 1:
        y = lp(560, 1010, not_p)
        with kon(c, 470, y, 1, -6):
            c.drawRect(skia.Rect(-120, -260, 120, 260), by('#F4ECDA'))
            c.drawRect(skia.Rect(-120, -260, 120, 260), cz('#B8A88A', 2, .6))
            el_yazi(c, 'Dokuzda,', -96, -150, 56, 1)
            el_yazi(c, 'çay bahçesi.', -96, -80, 56, 1)
    if papatya_p is not None and papatya_p < 1:
        y = lp(560, 1000, papatya_p)
        papatya(c, 650, y, 1.6, 12, sap=330)
    c.drawRect(cep, by(kar_renk(renk, '#000000', .08)))
    c.drawRect(cep, cz('#2A1E14', 6, .6))
    c.drawLine(cep.left() + 20, cep.top() + 30, cep.right() - 20, cep.top() + 30, cz('#C9A880', 3, .35))
    c.drawRect(skia.Rect(cep.left(), cep.top(), cep.right(), cep.top() + 70), by('#000', .25))
    if papatya_p is not None and papatya_p >= 1:
        papatya(c, 650, 930, 1.6, 12, sap=0)
    if not_p is not None and not_p >= 1:
        with kon(c, 470, 960, 1, -6):
            c.drawRect(skia.Rect(-120, -60, 120, 30), by('#F4ECDA'))
    if el_p > 0:
        ten = kar_renk(TEN_G, TEN_Y, 1)
        hx, hy = lp(1250, 760, el_p), lp(380, 560, el_p)
        c.drawPath(yl(f'M {hx+60:.0f} {hy-10:.0f} C {hx+200:.0f} {hy-60:.0f} {hx+400:.0f} {hy-120:.0f} {hx+700:.0f} {hy-160:.0f}'), cz(RENK['nermin']['hirka'], 120))
        c.drawRoundRect(skia.Rect(hx + 20, hy - 70, hx + 70, hy + 50), 20, 20, by('#F3E7DA'))
        with kon(c, hx, hy, 1.3, -20):
            c.drawPath(yl('M 30 -40 C -10 -56 -60 -40 -78 -6 C -92 22 -80 50 -50 56 C -10 64 30 40 40 10 Z'), by(ten))
            for i in range(3):
                c.drawPath(yl(f'M -70 {-2+i*16} C -100 {4+i*16} -120 {14+i*16} -128 {26+i*16}'), cz(ten, 15))
            c.drawPath(yl('M -40 -40 C -60 -60 -84 -64 -96 -50'), cz(ten, 15))
            c.drawPath(yl('M -60 0 C -40 10 -10 10 20 0'), cz('#A8604F', 2, .5))
    if gece:
        c.drawRect(skia.Rect(0, 0, W, H), by('#0B1030', .28))
        isik(c, 300, 600, 900, '#8FA6E8', .25)
        isik(c, 820, 300, 700, '#FFE2B0', .25)


def el_ele(c, t, saat='sabah', p=1.0):
    """masa üstünde tutuşan eller, yakın (sol: Nermin, sağ: Yusuf)"""
    S = SAAT[saat]
    bokeh_sahil(c, t, saat)
    with kon(c, 540, 1240, 2.4):
        masa_on(c, 0, 0, 1.0)
    ten_n, ten_y = kar_renk(TEN_G, TEN_Y, 1), kar_renk(TEN_G, TEN_Y, .95)
    x = lp(120, 0, yum(p))
    c.drawPath(yl(f'M -200 1500 C 0 1440 200 1330 {380-x:.0f} 1300'), cz(RENK['nermin']['hirka'], 150))
    c.drawPath(yl(f'M 1280 1560 C 1080 1480 860 1340 {700+x:.0f} 1300'), cz(RENK['yusuf']['ceket'], 160))
    with kon(c, 540, 1270, 1.6):
        c.drawPath(yl(f'M {-150-x/1.6:.0f} 30 C {-110-x/1.6:.0f} -20 {-40-x/1.6:.0f} -36 {20-x/3:.0f} -20 C {50-x/3:.0f} -10 {50-x/3:.0f} 30 {10-x/3:.0f} 46 C {-60-x/1.6:.0f} 70 {-130-x/1.6:.0f} 70 {-150-x/1.6:.0f} 30 Z'), by(ten_n))
        c.drawPath(yl(f'M {150+x/1.6:.0f} 20 C {110+x/1.6:.0f} -40 {30+x/3:.0f} -50 {-20+x/3:.0f} -30 C {-50+x/3:.0f} -14 {-46+x/3:.0f} 30 {-6+x/3:.0f} 50 C {60+x/1.6:.0f} 76 {130+x/1.6:.0f} 70 {150+x/1.6:.0f} 20 Z'), by(ten_y))
        for i in range(4):
            c.drawPath(yl(f'M {-10+i*16+x/3:.0f} -32 C {-16+i*16+x/3:.0f} -10 {-12+i*16+x/3:.0f} 20 {-4+i*16+x/3:.0f} 40'), cz('#A8604F', 2.4, .5))
        c.drawCircle(-40 - x / 1.6, 10, 9, cz('#E0B84A', 5))   # yüzük
    isik(c, S['gunes'][0], 400, 900, S['gunes'][2], .3)


def bos_masa(c, t, saat='sabah', cam=(540, 1215, 1.42), papatya_masada=False):
    c.save()
    kamera(c, *cam)
    sahil(c, t, saat, yaprak=False, ampul=False)
    sandalye_arka(c, 330, 1480, .95)
    sandalye_arka(c, 750, 1480, .95)
    masa_on(c, 540, 1430, icerik=(lambda cc: papatya(cc, 0, -4, .75, 80, sap=110)) if papatya_masada else None)
    c.restore()
    ampuller(c, t, SAAT[saat]['isik'] * (.4 if saat == 'sabah' else 1), 110)
    yapraklar(c, t, sonbahar=saat == 'sonbahar')
