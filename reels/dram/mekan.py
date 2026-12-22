"""Mekânlar: Kardelen istasyonu (2.5 boyutlu peron), tren, şefin odası, mektuplar."""
import functools
import math

import numpy as np
import skia

from .cizim import *  # noqa: F401,F403
from .cizim import by, cz, dg, rg, yl, kon, kar_renk, lp, cl, katman, egri, isik, yaz, atki, kagit, ar, yum, gen
from .kisiler import _cicek

# ------------------------------------------------------------------ mevsim / saat renkleri
HAVA = dict(
    kis=dict(gok=['#0D1433', '#24306A', '#5A5E9C', '#C795A8', '#F2B48C'], dag=['#6F74AE', '#4A5390', '#303A70'], cam='#1F2A55', yer=['#C2CDEB', '#95A5D4', '#6C7DB4'],
             duvar='#6A6386', duvar_k='#3C3A62', karli=1, ay=0),
    gece=dict(gok=['#070B20', '#101A42', '#1E2B62', '#33427F', '#4C5A95'], dag=['#38447C', '#28336A', '#1B2450'], cam='#131B3E', yer=['#8C9CCB', '#6475AC', '#445287'],
              duvar='#4B4870', duvar_k='#26264A', karli=1, ay=1),
    firtina=dict(gok=['#0A0F24', '#17203F', '#2B3560', '#46507D', '#5F6890'], dag=['#46507D', '#353F6B', '#262F57'], cam='#1A2246', yer=['#97A3C8', '#7180AD', '#4F5D8C'],
                 duvar='#4B4870', duvar_k='#26264A', karli=1, ay=0),
    safak=dict(gok=['#5C78B8', '#93A6D8', '#E2B9C8', '#FFCFA6', '#FFE6BE'], dag=['#B7A8CC', '#8F8CBF', '#6F76AE'], cam='#4C5C92', yer=['#FFF3EA', '#DCDDF3', '#B0BAE2'],
               duvar='#B79AA2', duvar_k='#80708F', karli=1, ay=0),
    ilkbahar=dict(gok=['#6FA8D8', '#A5CDE6', '#E3E4DC', '#FBE3CF', '#FFE9D2'], dag=['#A9BFD2', '#86A9B4', '#6B9490'], cam='#4F7F63', yer=['#A9C77A', '#86AE62', '#5F8A4C'],
                  duvar='#C2AFA6', duvar_k='#8D8088', karli=0, ay=0),
    yaz=dict(gok=['#3E7FC0', '#7FB2DA', '#F4D9A0', '#FFC271', '#FFB05E'], dag=['#C2A38C', '#A3846F', '#8A7355'], cam='#5E7A45', yer=['#E2C873', '#C9A855', '#9A7F3E'],
             duvar='#CDAF94', duvar_k='#92786F', karli=0, ay=0),
    sonbahar=dict(gok=['#56618E', '#8C86A4', '#D9A88C', '#F09A62', '#F7B27A'], dag=['#A68390', '#85697E', '#6A5568'], cam='#8C5A3C', yer=['#C78B4C', '#A76E3C', '#7A4E31'],
                  duvar='#B08F88', duvar_k='#775F6C', karli=0, ay=0),
    ani=dict(gok=['#8A6E62', '#C09A7C', '#EBC79C', '#F9DFB4', '#FFE9C6'], dag=['#CDAE93', '#B39480', '#957A6C'], cam='#7A6455', yer=['#FFF1DA', '#E8CFB2', '#C7A78C'],
             duvar='#BE9C82', duvar_k='#8E6F60', karli=1, ay=0),
)


@functools.lru_cache(16)
def _gok_resmi(hava, tohum=2):
    """gökyüzü + dağlar + çamlar, geniş ve önceden çizilmiş (1600x1500); ufuk y=1000"""
    h = HAVA[hava]
    s = skia.Surface(1700, 1500)
    c = s.getCanvas()
    c.drawRect(skia.Rect(0, 0, 1700, 1500), by('#000', 1, shader=dg(0, 0, 0, 1010, h['gok'], [0, .35, .62, .86, 1])))
    r = np.random.default_rng(tohum)
    if hava in ('gece', 'kis'):
        for _ in range(130):
            x, y = r.random() * 1700, r.random() ** 1.5 * 620
            c.drawCircle(x, y, .8 + 1.5 * r.random(), by('#FFFFFF', (.25 + .6 * r.random()) * (1 if hava == 'gece' else .55) * (1 - y / 800)))
    if h['ay']:
        isik(c, 1230, 520, 330, '#DDE6FF', .38)
        c.drawCircle(1230, 520, 58, by('#F4F1E6'))
        for x, y, q in ((-18, -12, 11), (14, 16, 8), (20, -20, 6), (-10, 24, 6)):
            c.drawCircle(1230 + x, 520 + y, q, by('#D8D6D8', .7))
    if hava in ('yaz', 'safak', 'ilkbahar', 'ani', 'sonbahar'):
        gx, gy = (1130, 830) if hava != 'ilkbahar' else (1150, 420)
        isik(c, gx, gy, 620, '#FFF0C8', .55)
        c.drawCircle(gx, gy, 66, by('#FFF8E4', .95))
    # bulutlar
    for i in range(16):
        x, y, w = r.random() * 1700, 330 + r.random() * 470, 180 + r.random() * 330
        c.drawOval(skia.Rect(x - w, y - w * .055, x + w, y + w * .055), by(h['gok'][3], .22 + .25 * r.random(), bulan=16))
    # dağlar
    for j, renk in enumerate(h['dag']):
        taban, yuk, adim = 1010, (370, 235, 130)[j], (150, 110, 80)[j]
        pts, x = [], -100
        while x < 1850:
            pts.append((x, taban - yuk * (.45 + .55 * r.random())))
            x += adim * (.7 + .6 * r.random())
        p = skia.Path()
        p.moveTo(-100, taban + 20)
        for q in pts:
            p.lineTo(*q)
        p.lineTo(1850, taban + 20)
        p.close()
        c.drawPath(p, by('#000', 1, shader=dg(0, taban - yuk, 0, taban, [kar_renk(renk, '#FFFFFF', .10), kar_renk(renk, h['gok'][3], .35)])))
        if h['karli'] and j < 2:
            c.save()
            c.clipPath(p, True)
            for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
                if y1 < y0 and y1 < taban - yuk * .6:
                    k = skia.Path()
                    k.moveTo(x1, y1 - 3)
                    k.lineTo(x1 - 46, y1 + 74)
                    k.lineTo(x1 - 20, y1 + 60)
                    k.lineTo(x1 - 4, y1 + 92)
                    k.lineTo(x1 + 18, y1 + 58)
                    k.lineTo(x1 + 48, y1 + 82)
                    k.close()
                    c.drawPath(k, by('#FFFFFF', .42 if hava != 'gece' else .25))
            c.restore()
    # çamlar / ağaçlar
    for i in range(64):
        x = i * 27 + r.random() * 20
        b = 70 + 95 * r.random() + 60 * abs(x - 850) / 850
        agac(c, x, 1022, b, h['cam'], h['karli'], hava, r)
    c.drawRect(skia.Rect(0, 900, 1700, 1060), by('#000', .55, shader=dg(0, 890, 0, 1040, [(h['gok'][4], 0), (h['gok'][3], .9)])))
    return s.makeImageSnapshot()


def agac(c, x, y, b, renk, karli, hava, r):
    if hava in ('ilkbahar', 'sonbahar') and r.random() < .45:
        ton = {'ilkbahar': ['#F3B9C6', '#F7D0D6', '#8DB56F'], 'sonbahar': ['#E08A3C', '#C9562F', '#E8B04A']}[hava]
        c.drawLine(x, y, x, y - b * .5, cz('#5A4038', 5))
        for k in range(6):
            c.drawCircle(x + (r.random() - .5) * b * .5, y - b * (.5 + .4 * r.random()), b * .2, by(ton[k % 3], .9))
        return
    for k in range(3):
        g = b * (.42 - .10 * k)
        yy = y - b * (.10 + .27 * k)
        p = yl(f'M {x-g:.1f} {yy:.1f} L {x:.1f} {yy-b*.46:.1f} L {x+g:.1f} {yy:.1f} Q {x:.1f} {yy+b*.06:.1f} {x-g:.1f} {yy:.1f} Z')
        c.drawPath(p, by(kar_renk(renk, '#000000', .12 * (2 - k))))
        if karli:
            c.drawPath(yl(f'M {x-g*.62:.1f} {yy-b*.17:.1f} L {x:.1f} {yy-b*.46:.1f} L {x+g*.3:.1f} {yy-b*.31:.1f} Q {x:.1f} {yy-b*.16:.1f} {x-g*.62:.1f} {yy-b*.17:.1f} Z'), by('#EAF0FF', .5))


# ------------------------------------------------------------------ kamera
class Kam:
    """2.5B kamera: x sağ, y yukarı, z ileri. hz: ufkun ekrandaki yeri"""

    def __init__(self, x=0, y=330, z=-1500, f=1150, hz=880):
        self.x, self.y, self.z, self.f, self.hz = x, y, z, f, hz

    def __call__(self, x, y, z):
        d = max(20, z - self.z)
        s = self.f / d
        return W / 2 + (x - self.x) * s, self.hz + (self.y - y) * s, s


def fon(c, kam, hava, kay=1.0, z=1.0):
    """gök + yer"""
    h = HAVA[hava]
    im = _gok_resmi(hava)
    s = 1.16 * z
    x = W / 2 - 850 * s - kam.x * .05 * kay
    y = kam.hz - 1008 * s
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    c.drawRect(skia.Rect(-600, -900, 2400, 1), by(h['gok'][0]))
    c.drawImage(im, 0, 0, skia.SamplingOptions(skia.FilterMode.kLinear))
    c.restore()
    c.drawRect(skia.Rect(0, kam.hz - 2, W, H + 5), by('#000', 1, shader=dg(0, kam.hz, 0, H, [kar_renk(h['yer'][1], h['gok'][3], .35), h['yer'][0], h['yer'][1], h['yer'][2]], [0, .16, .55, 1])))
    if h['karli']:
        kagit(c, skia.Rect(0, kam.hz, W, H), .22, 3.0, 3)


def raylar(c, kam, hava, x0=640, z0=-6000, z1=9000):
    h = HAVA[hava]
    # peron kenarı ve ray yatağı
    a = [kam(x0 - 130, 0, z) for z in (kam.z + 60, z1)]
    b = [kam(x0 + 640, 0, z) for z in (z1, kam.z + 60)]
    p = skia.Path()
    p.addPoly([skia.Point(q[0], q[1]) for q in a + b], True)
    c.drawPath(p, by(kar_renk(h['yer'][2], '#1A1F3E', .35)))
    p = skia.Path()
    e = [kam(x0 - 160, 0, z) for z in (kam.z + 60, z1)] + [kam(x0 - 120, 0, z) for z in (z1, kam.z + 60)]
    p.addPoly([skia.Point(q[0], q[1]) for q in e], True)
    c.drawPath(p, by('#FFFFFF' if h['karli'] else '#D8CDBB', .85))
    z = math.ceil((kam.z + 90) / 110) * 110
    while z < min(z1, kam.z + 6500):
        l_, r_ = kam(x0 + 20, 0, z), kam(x0 + 440, 0, z)
        c.drawLine(l_[0], l_[1], r_[0], r_[1], cz('#2B2438', max(1, 34 * l_[2]), .55, uc=False))
        z += 110
    for x in (x0 + 90, x0 + 370):
        p = skia.Path()
        q = [kam(x - 9, 0, kam.z + 60), kam(x - 9, 0, z1), kam(x + 9, 0, z1), kam(x + 9, 0, kam.z + 60)]
        p.addPoly([skia.Point(k[0], k[1]) for k in q], True)
        c.drawPath(p, by('#C9D3F0'))


# ------------------------------------------------------------------ istasyon binası
def saat_ciz(c, r, sa, dk, isikli=1.0):
    c.drawCircle(0, 6, r * 1.12, by('#0E1230', .5, bulan=8))
    c.drawCircle(0, 0, r * 1.12, by('#3A2F3F'))
    c.drawCircle(0, 0, r, by(kar_renk('#A9A3B8', '#FFF1D2', isikli)))
    for i in range(12):
        a = i * math.pi / 6
        r0 = r * (.72 if i % 3 == 0 else .82)
        c.drawLine(math.sin(a) * r0, -math.cos(a) * r0, math.sin(a) * r * .92, -math.cos(a) * r * .92, cz('#2B2030', r * (.07 if i % 3 == 0 else .035)))
    a = (sa % 12 + dk / 60) * math.pi / 6
    c.drawLine(0, 0, math.sin(a) * r * .5, -math.cos(a) * r * .5, cz('#2B2030', r * .09))
    a = dk * math.pi / 30
    c.drawLine(0, 0, math.sin(a) * r * .78, -math.cos(a) * r * .78, cz('#2B2030', r * .06))
    c.drawCircle(0, 0, r * .07, by('#8A1226'))


def pencere(c, x, y, w, h, g=1.0, golge=None):
    """kemerli pencere: (x, y) alt orta"""
    k = yl(f'M {x-w/2} {y} L {x-w/2} {y-h+w*.35} Q {x-w/2} {y-h} {x} {y-h} Q {x+w/2} {y-h} {x+w/2} {y-h+w*.35} L {x+w/2} {y} Z')
    c.drawPath(k, cz('#D9CFD6', 30, .55))
    c.drawPath(k, by('#1B1E3C'))
    if g > 0:
        c.drawPath(k, by('#000', g, shader=rg(x, y - h * .42, h * .72, ['#FFE9B4', '#FFC06A', '#C8743A'], [0, .5, 1])))
    if golge:
        c.save()
        c.clipPath(k, True)
        golge(c)
        c.restore()
    c.drawPath(k, cz('#33283A', 13))
    c.drawLine(x, y, x, y - h, cz('#33283A', 9))
    for q in (.36, .68):
        c.drawLine(x - w / 2, y - h * q, x + w / 2, y - h * q, cz('#33283A', 9))
    c.drawRoundRect(skia.Rect(x - w / 2 - 26, y - 4, x + w / 2 + 26, y + 24), 6, 6, by('#8A80A0'))


def istasyon(c, t, hava='kis', g=1.0, sa=17, dk=40, duman=True, golge=None, tabela=True):
    """bina önden; (0,0) zemin ortası. g: iç ışık"""
    h = HAVA[hava]
    d0, d1 = h['duvar'], h['duvar_k']
    c.drawRect(skia.Rect(-1150, -1190, 1150, 0), by('#000', 1, shader=dg(-1150, -1190, 700, 0, [d1, d0, kar_renk(d0, d1, .4)], [0, .55, 1])))
    r = np.random.default_rng(4)
    for i in range(80):
        x, y = -1130 + r.random() * 2200, -1160 + r.random() * 1140
        c.drawRoundRect(skia.Rect(x, y, x + 70 + 60 * r.random(), y + 38), 7, 7, by(kar_renk(d0, '#FFFFFF' if i % 2 else '#000000', .3), .16))
    c.drawRect(skia.Rect(-1165, -110, 1165, 0), by(kar_renk(d1, '#000000', .15), .75))
    for x in (-1150, 1090):
        for k in range(10):
            c.drawRoundRect(skia.Rect(x + (0 if k % 2 else -14), -1180 + k * 108, x + 60 + (0 if k % 2 else 14), -1086 + k * 108), 6, 6, by(kar_renk(d0, '#FFFFFF', .20), .7))
    c.drawRect(skia.Rect(-1150, -1190, 1150, -1080), by('#0B0F28', .45, shader=dg(0, -1190, 0, -1050, [('#0B0F28', .9), ('#0B0F28', 0)])))
    for i, x in enumerate((-880, -470, 470, 880)):
        pencere(c, x, -330, 230, 470, g, golge if i == 1 else None)
    # kapı
    k = yl('M -150 0 L -150 -540 Q -150 -690 0 -690 Q 150 -690 150 -540 L 150 0 Z')
    c.drawPath(k, cz('#D9CFD6', 34, .55))
    c.drawPath(k, by('#4A2E2A'))
    for m in (-1, 1):
        q = skia.Rect(min(20 * m, 122 * m), -520, max(20 * m, 122 * m), -230)
        c.drawRoundRect(q, 10, 10, by('#1B1E3C'))
        if g > 0:
            c.drawRoundRect(q, 10, 10, by('#000', g, shader=rg(0, -380, 260, ['#FFE9B4', '#FFC06A', '#C8743A'], [0, .5, 1])))
        c.drawRoundRect(q, 10, 10, cz('#2C1A1A', 9))
        c.drawRoundRect(skia.Rect(min(20 * m, 122 * m), -196, max(20 * m, 122 * m), -40), 8, 8, cz('#2C1A1A', 7, .7))
        c.drawCircle(16 * m, -270, 9, by('#E0B45C'))
    c.drawLine(0, 0, 0, -560, cz('#2C1A1A', 7))
    c.drawPath(yl('M -130 -560 Q -120 -668 0 -670 Q 120 -668 130 -560 Z'), by(kar_renk('#1B1E3C', '#FFC878', g)))
    for a in (-60, 0, 60):
        c.drawLine(0, -560, a * 1.6, -668 + abs(a) * .5, cz('#2C1A1A', 7))
    # çatı
    cat = yl('M -1330 -1160 L -1050 -1600 L 1050 -1600 L 1330 -1160 Z')
    c.drawPath(cat, by('#4A3148'))
    c.save()
    c.clipPath(cat, True)
    for k in range(11):
        c.drawLine(-1330, -1190 - k * 42, 1330, -1190 - k * 42, cz('#2B1C32', 5, .6))
    c.restore()
    if duman:
        c.drawRect(skia.Rect(640, -1790, 750, -1560), by('#5B4658'))
        c.drawRoundRect(skia.Rect(625, -1812, 765, -1776), 8, 8, by('#EDF2FF' if h['karli'] else '#7A6070'))
        for i in range(9):
            u = ((t * .16 + i / 9) % 1)
            c.drawCircle(695 + 130 * u + 26 * math.sin(i * 2 + t), -1830 - 460 * u, 34 + 90 * u, by('#D5D3E6', .34 * (1 - u), bulan=20))
    # üçgen alınlık
    al = yl('M -440 -1160 L 0 -1690 L 440 -1160 Z')
    c.drawPath(al, by(d0))
    c.drawPath(al, by('#000', .8, shader=dg(-400, 0, 420, 0, [(d1, .95), (d1, 0), ('#FFD9A8', .12)])))
    if h['karli']:
        kar_c = yl('M -1356 -1150 C -1330 -1190 -1090 -1610 -1060 -1640 C -900 -1664 900 -1664 1060 -1640 C 1090 -1610 1330 -1190 1356 -1150 C 1320 -1120 1290 -1158 1240 -1140 C 1180 -1112 1130 -1168 1060 -1142 C 1000 -1118 960 -1170 900 -1146 C 820 -1112 770 -1166 700 -1142 C 640 -1120 590 -1160 520 -1146 L 470 -1150 L 60 -1640 L -60 -1640 L -470 -1150 L -520 -1146 C -590 -1160 -640 -1120 -700 -1142 C -770 -1166 -820 -1112 -900 -1146 C -960 -1170 -1000 -1118 -1060 -1142 C -1130 -1168 -1180 -1112 -1240 -1140 C -1290 -1158 -1320 -1120 -1356 -1150 Z')
        c.drawPath(kar_c, by('#000', 1, shader=dg(0, -1650, 0, -1120, ['#F6F8FF', h['yer'][0], h['yer'][1]])))
        c.drawPath(yl('M -486 -1130 L -6 -1716 L 6 -1716 L 486 -1130 C 470 -1108 440 -1120 430 -1144 L 0 -1650 L -430 -1144 C -440 -1120 -470 -1108 -486 -1130 Z'), by('#000', 1, shader=dg(0, -1716, 0, -1120, ['#FFFFFF', h['yer'][0]])))
        for i in range(34):
            x = -1300 + i * 79 + 20 * r.random()
            if abs(x) < 450:
                continue
            u = 26 + 62 * r.random()
            c.drawPath(yl(f'M {x-7:.0f} -1140 L {x:.0f} {-1140+u:.0f} L {x+7:.0f} -1140 Z'), by('#E9F2FF', .75))
    else:
        c.drawPath(yl('M -486 -1130 L 0 -1716 L 486 -1130 L 430 -1130 L 0 -1650 L -430 -1130 Z'), by('#5A3E50'))
    with kon(c, 0, -1330):
        saat_ciz(c, 104, sa, dk, max(.25, g))
    # tabela
    if tabela:
        c.drawRoundRect(skia.Rect(-330, -930, 330, -790), 14, 14, by('#0B0F28', .5, bulan=10))
        c.drawRoundRect(skia.Rect(-330, -940, 330, -800), 14, 14, by('#22305F'))
        c.drawRoundRect(skia.Rect(-316, -926, 316, -814), 9, 9, cz('#EDE6DC', 5))
        yaz(c, 'KARDELEN', 0, -838, 'kalin', 96, '#F6EFE2', aralik=8)
    if h['karli'] and tabela:
        c.drawPath(yl('M -338 -936 C -300 -972 -200 -958 -120 -966 C 0 -976 120 -958 220 -968 C 290 -972 330 -960 338 -936 C 300 -926 -300 -926 -338 -936 Z'), by('#F6F8FF'))
    # duvar lambaları
    for m in (-1, 1):
        with kon(c, 250 * m, -560):
            c.drawPath(yl('M -22 -46 L 22 -46 L 30 34 L -30 34 Z'), by(kar_renk('#3A3448', '#FFE3A0', g)))
            c.drawPath(yl('M -34 -46 L 34 -46 L 0 -84 Z M -34 34 L 34 34 L 24 50 L -24 50 Z'), by('#2C2436'))
            if g > 0:
                isik(c, 0, 0, 420, '#FFB65C', .55 * g)


def bank(c, karli=True):
    for m in (-1, 1):
        c.drawPath(yl(f'M {250*m} -6 L {238*m} -200 L {252*m} -452'), cz('#1E1A30', 17))
        c.drawPath(yl(f'M {238*m} -200 L {270*m} -196 L {282*m} -6'), cz('#1E1A30', 15))
    for y in (-440, -386, -332):
        c.drawRoundRect(skia.Rect(-300, y - 21, 300, y + 21), 9, 9, by('#000', 1, shader=dg(-300, 0, 300, 0, ['#4A2F2A', '#7A4E37', '#B27A4C'])))
        c.drawLine(-290, y - 13, 290, y - 13, cz('#FFDDA8', 2.5, .25))
    c.drawRoundRect(skia.Rect(-312, -224, 312, -186), 10, 10, by('#000', 1, shader=dg(-312, 0, 312, 0, ['#3E2724', '#6B432F', '#A06B42'])))
    if karli:
        c.drawPath(yl('M -304 -458 C -290 -486 -240 -478 -190 -482 C -120 -490 120 -490 190 -482 C 240 -478 290 -486 304 -458 C 200 -450 -200 -450 -304 -458 Z'), by('#F4F7FF'))
        for m in (-1, 1):
            c.drawPath(yl(f'M {314*m} -220 C {306*m} -254 {240*m} -262 {176*m} -246 C {160*m} -232 {156*m} -222 {160*m} -218 Z'), by('#F4F7FF'))


def direk(c, g=1.0, t=0.0, karli=True):
    """peron lambası; (0,0) zemin"""
    c.drawPath(yl('M -26 0 L -16 -60 L 16 -60 L 26 0 Z'), by('#1C1930'))
    c.drawLine(0, -20, 0, -900, cz('#1C1930', 17))
    c.drawPath(yl('M 0 -880 C 0 -960 90 -960 104 -900'), cz('#1C1930', 13))
    c.drawPath(yl('M 60 -896 L 148 -896 L 126 -940 L 82 -940 Z'), by('#1C1930'))
    if karli:
        c.drawPath(yl('M 74 -938 C 84 -960 124 -960 134 -938 Z'), by('#F4F7FF'))
    if g > 0:
        c.drawPath(yl('M 72 -896 C 74 -850 134 -850 136 -896 Z'), by('#FFE9B4', g))
        c.drawPath(yl('M 72 -890 L 136 -890 L 380 -10 L -190 -10 Z'), by('#000', .28 * g, mod=skia.BlendMode.kScreen, shader=dg(0, -890, 0, 0, [('#FFCB7E', 1), ('#FFCB7E', 0)])))
        isik(c, 104, -876, 520, '#FFBE6B', .55 * g)
        isik(c, 104, -872, 130, '#FFF0C8', .7 * g)


def yerde(c, kam, x, z):
    """with yerde(c, kam, x, z): o noktada dünya ölçeğinde çiz"""
    sx, sy, s = kam(x, 0, z)
    return kon(c, sx, sy, s)


def golge_yer(c, kam, x, z, gen_, a=.35, renk='#131A45'):
    sx, sy, s = kam(x, 0, z)
    c.drawOval(skia.Rect(sx - gen_ * s, sy - gen_ * .13 * s, sx + gen_ * s, sy + gen_ * .13 * s), by(renk, a, bulan=max(1, 14 * s)))


def isik_yer(c, kam, x, z, r, a=.5, renk='#FFB865'):
    sx, sy, s = kam(x, 0, z)
    isik(c, sx, sy, r * s, renk, a, ry=r * s * .26)


def atki_yer(c, kam, z0, z1, genlik=250, dalga=330, faz=0.0, gen_=112, x0=0, n=150, sutun=9, buyu=1.0):
    """yerde kameraya doğru kıvrılan atkı: z0 (uzak, bank) → z1 (yakın)"""
    zs = np.linspace(z0, z1, n)
    zs = zs[zs > kam.z + 105]
    if len(zs) < 4:
        return
    P, G = [], []
    for z in zs:
        u = (z0 - z)
        x = x0 + genlik * math.sin(u / dalga + faz) * min(1, u / 260) * (1 + u / 9000)
        sx, sy, s = kam(x, 0, z)
        P.append((sx, sy))
        G.append(gen_ * s * buyu)
    # yatay giderken perspektif incelmesi
    P = np.array(P)
    d = np.gradient(P, axis=0)
    aci = np.abs(d[:, 0]) / (np.hypot(d[:, 0], d[:, 1]) + 1e-6)
    G = np.array(G) * (1 - .62 * aci ** 2)
    atki(c, P, G, sutun=sutun, sacak=False, golge=.45)


# ------------------------------------------------------------------ tren
def vagon(c, w=2600, isikli=1.0, ic=None, kapi_x=None, renk='#2C5A55'):
    """vagon yandan (önden bakış); (0,0) = peron hizası, vagonun orta altı"""
    c.drawRect(skia.Rect(-w / 2, 0, w / 2, 120), by('#15121F'))
    for x in np.arange(-w / 2 + 260, w / 2, 640):
        for k in (-90, 90):
            c.drawCircle(x + k, 96, 74, by('#241F30'))
            c.drawCircle(x + k, 96, 52, cz('#6D6680', 9))
    c.drawRect(skia.Rect(-w / 2, -1010, w / 2, 6), by('#000', 1, shader=dg(0, -1010, 0, 0, [kar_renk(renk, '#FFFFFF', .18), renk, kar_renk(renk, '#000000', .35)])))
    c.drawRect(skia.Rect(-w / 2, -330, w / 2, -296), by('#E6C98C'))
    c.drawRect(skia.Rect(-w / 2, -282, w / 2, -274), by('#E6C98C', .8))
    c.drawPath(yl(f'M {-w/2} -1010 C {-w/2} -1100 {-w/2+60} -1120 {-w/2+160} -1124 L {w/2-160} -1124 C {w/2-60} -1120 {w/2} -1100 {w/2} -1010 Z'), by('#3B3548'))
    c.drawPath(yl(f'M {-w/2} -1090 C {-w/2+90} -1160 {w/2-90} -1160 {w/2} -1090 C {w/2-200} -1110 {-w/2+200} -1110 {-w/2} -1090 Z'), by('#F4F7FF', .95))
    for x in np.arange(-w / 2 + 210, w / 2 - 100, 330):
        if kapi_x is not None and abs(x - kapi_x) < 300:
            continue
        r = skia.Rect(x - 105, -830, x + 105, -500)
        c.drawRoundRect(r, 22, 22, by('#1B1E3C'))
        if isikli:
            c.drawRoundRect(r, 22, 22, by('#000', isikli, shader=rg(x, -640, 260, ['#FFEDBE', '#FFC677', '#CC7C40'], [0, .5, 1])))
        c.drawRoundRect(r, 22, 22, cz('#E6C98C', 8))
        c.drawLine(x - 105, -720, x + 105, -720, cz('#8A6A3E', 7))
    if kapi_x is not None:
        r = skia.Rect(kapi_x - 190, -960, kapi_x + 190, 0)
        c.drawRect(r, by('#000', 1, shader=rg(kapi_x, -620, 620, ['#FFF0C8', '#FFC677', '#9C5A34'], [0, .45, 1])))
        c.drawRect(r, cz('#E6C98C', 12, uc=False))
        if ic:
            c.save()
            c.clipRect(r, True)
            ic(c)
            c.restore()
        for m in (-1, 1):
            c.drawLine(kapi_x + 214 * m, -560, kapi_x + 214 * m, -160, cz('#E6C98C', 13))
        c.drawRect(skia.Rect(kapi_x - 210, -8, kapi_x + 210, 34), by('#3B3548'))


def tren_arka(c, isikli=1.0):
    """giden trenin arkası; (0,0) ray hizası, yarı genişlik 230"""
    c.drawRoundRect(skia.Rect(-232, -760, 232, -90), 46, 46, by('#23423F'))
    c.drawPath(yl('M -240 -700 C -230 -800 230 -800 240 -700 C 120 -730 -120 -730 -240 -700 Z'), by('#F4F7FF'))
    c.drawRoundRect(skia.Rect(-72, -640, 72, -120), 12, 12, by('#1B302E'))
    for x in (-150, 0, 150):
        c.drawRoundRect(skia.Rect(x - 50, -620, x + 50, -430), 12, 12, by('#FFD48A', isikli))
    c.drawRect(skia.Rect(-236, -110, 236, -40), by('#15121F'))
    for m in (-1, 1):
        c.drawCircle(178 * m, -200, 26, by('#FF9E5E'))
        isik(c, 178 * m, -200, 210, '#FF8A4C', .8)


def buhar(c, t, x, y, n=16, r=120, a=.35, renk='#FFFFFF', genis=700, yuk=180, tohum=5):
    q = np.random.default_rng(tohum)
    for i in range(n):
        u = (t * (.14 + .10 * q.random()) + q.random()) % 1
        xx = x + (q.random() - .5) * genis + 120 * u
        c.drawCircle(xx, y - yuk * u * (.5 + q.random()), r * (.5 + .9 * u), by(renk, a * math.sin(math.pi * u), bulan=r * .3))


# ------------------------------------------------------------------ oda
def ahsap(c, r, renk='#6B432F', yon='yatay', n=9, tohum=3):
    c.drawRect(r, by(renk))
    q = np.random.default_rng(tohum)
    c.save()
    c.clipRect(r, True)
    W_, H_ = r.width(), r.height()
    for i in range(n * 5):
        a = q.random()
        if yon == 'yatay':
            y = r.top() + a * H_
            c.drawPath(yl(f'M {r.left():.0f} {y:.0f} C {r.left()+W_*.3:.0f} {y+14*(q.random()-.5):.0f} {r.left()+W_*.7:.0f} {y+20*(q.random()-.5):.0f} {r.right():.0f} {y+6:.0f}'),
                       cz('#2A1512' if i % 2 else '#D79A66', 1 + 3 * q.random(), .16))
        else:
            x = r.left() + a * W_
            c.drawPath(yl(f'M {x:.0f} {r.top():.0f} C {x+14*(q.random()-.5):.0f} {r.top()+H_*.3:.0f} {x+20*(q.random()-.5):.0f} {r.top()+H_*.7:.0f} {x+5:.0f} {r.bottom():.0f}'),
                       cz('#2A1512' if i % 2 else '#D79A66', 1 + 3 * q.random(), .16))
    c.restore()


def lamba(c, g=1.0, t=0.0):
    """masa gaz lambası; (0,0) taban"""
    c.drawOval(skia.Rect(-62, -20, 62, 14), by('#8A6630'))
    c.drawPath(yl('M -44 -14 C -60 -70 -40 -96 0 -96 C 40 -96 60 -70 44 -14 Z'), by('#000', 1, shader=dg(-50, 0, 50, 0, ['#8A6630', '#F0CC7A', '#8A6630'])))
    c.drawRect(skia.Rect(-26, -118, 26, -94), by('#6E4E22'))
    sis = yl('M -30 -118 C -62 -170 -56 -216 -24 -250 L -20 -330 L 20 -330 L 24 -250 C 56 -216 62 -170 30 -118 Z')
    c.drawPath(sis, by('#FFE3A8', .20 + .28 * g))
    if g > 0:
        f = 1 + .07 * math.sin(t * 11) + .05 * math.sin(t * 27)
        c.drawPath(yl(f'M 0 {-206-24*f:.1f} C 24 -186 22 -138 0 -128 C -22 -138 -24 -186 0 {-206-24*f:.1f} Z'), by('#FFB347', g, bulan=5))
        c.drawPath(yl(f'M 0 {-196-16*f:.1f} C 15 -180 13 -140 0 -132 C -13 -140 -15 -180 0 {-196-16*f:.1f} Z'), by('#FFF6D8', g))
    c.drawPath(sis, cz('#FFF6E0', 3, .55))
    c.drawLine(-32, -200, -30, -160, cz('#FFFFFF', 5, .5))
    if g > 0:
        isik(c, 0, -180, 900, '#FFA94D', .62 * g)
        isik(c, 0, -180, 260, '#FFE0A0', .60 * g)


def oda(c, t, g=1.0, disari='gece', kar_=True, sapka=True, dis=None):
    """şefin odası, önden; ekran koordinatı (1080x1920). Masa üstü y=1250. dis(c): pencereden görünen"""
    c.drawRect(skia.Rect(-400, -400, 1500, 2400), by('#000', 1, shader=dg(0, 0, 0, 1300, ['#1E1A38', '#33284A', '#4A3550'])))
    for i in range(-3, 14):
        c.drawLine(i * 118, -400, i * 118, 1300, cz('#120E26', 3, .5))
        c.drawLine(i * 118 + 4, -400, i * 118 + 4, 1300, cz('#FFD9A0', 1.5, .07))
    # pencere
    k = skia.Rect(330, 330, 830, 930)
    c.save()
    c.clipRect(k, True)
    if dis:
        dis(c)
    else:
        c.drawRect(k, by('#000', 1, shader=dg(0, 330, 0, 930, ['#0D1538', '#243168', '#5563A0'])))
        c.translate(200, 200)
        c.scale(.6, .6)
        kar(c, t, 120, 60, 1.0, .9, 8)
    c.restore()
    c.drawRect(k, cz('#8A5F3C', 30, uc=False))
    c.drawLine(580, 330, 580, 930, cz('#8A5F3C', 16))
    c.drawLine(330, 600, 830, 600, cz('#8A5F3C', 16))
    c.drawRect(skia.Rect(300, 930, 860, 966), by('#A87548'))
    c.drawPath(yl('M 346 930 C 380 890 440 912 500 908 C 560 902 560 916 572 930 Z M 588 930 C 640 900 760 912 814 880 L 814 930 Z'), by('#EAF0FF', .9))
    # askı + şapka + saat
    c.drawRoundRect(skia.Rect(60, 560, 270, 590), 8, 8, by('#7A5236'))
    for x in (100, 165, 230):
        c.drawPath(yl(f'M {x} 590 C {x} 626 {x+24} 626 {x+24} 602'), cz('#C9A66B', 7))
    if sapka:
        from .kisiler import _sapka
        with kon(c, 172, 712, .95, -8):
            _sapka(c)
    with kon(c, 950, 470, .85):
        saat_ciz(c, 74, 23, 50, .5 * g)


def masa(c, y=1250, g=1.0):
    ahsap(c, skia.Rect(-400, y, 1500, y + 64), '#8A5A38')
    c.drawLine(-400, y + 3, 1500, y + 3, cz('#FFD9A0', 4, .4 * g))
    ahsap(c, skia.Rect(-400, y + 64, 1500, 2400), '#5A3728', tohum=8)
    c.drawRect(skia.Rect(-400, y + 64, 1500, y + 130), by('#000', .8, shader=dg(0, y + 64, 0, y + 130, [('#150A14', .8), ('#150A14', 0)])))


# ------------------------------------------------------------------ mektup, zarf
def zarf(c, w=420, h=270, ust=('Anneme', 'Kardelen İstasyonu'), pul=False, eski=.5, sayi=None, a=1.0):
    """(0,0) orta"""
    r = skia.Rect(-w / 2, -h / 2, w / 2, h / 2)
    c.drawRect(skia.Rect(r.left() + 5, r.top() + 9, r.right() + 5, r.bottom() + 12), by('#0A0618', .45 * a, bulan=9))
    ana = kar_renk('#F6ECD8', '#E2C99C', eski)
    c.drawRoundRect(r, 5, 5, by(ana, a))
    c.save()
    c.clipRect(r, True)
    kagit(c, r, .30, 1.4, 2)
    c.drawRect(r, by('#000', .5, shader=rg(0, 0, w * .75, [('#8A5A2C', 0), ('#8A5A2C', .05), ('#8A5A2C', .5)], [0, .6, 1])))
    c.restore()
    c.drawPath(yl(f'M {-w/2} {-h/2} L 0 {h*.06} L {w/2} {-h/2}'), cz('#B08A58', 2, .28))
    if pul == 'bos':
        k = skia.Rect(w / 2 - w * .22, -h / 2 + h * .09, w / 2 - w * .06, -h / 2 + h * .43)
        p = cz('#A0502E', 4, .9)
        p.setPathEffect(skia.DashPathEffect.Make([12, 9], 0))
        c.drawRect(k, p)
    for i, s in enumerate(ust):
        yaz(c, s, -w * .02, h * (.10 + .20 * i), 'el', h * (.27 if i == 0 else .155), '#2B2A5C', .92)
    if sayi:
        yaz(c, sayi, -w / 2 + w * .06, -h / 2 + h * .17, 'el', h * .13, '#6E4E36', .8, hiza='sol')


def kagit_sayfa(c, w=760, h=1000, cizgi=True, eski=.35, satir=74, ust=150):
    """mektup kâğıdı; (0,0) sol üst"""
    r = skia.Rect(0, 0, w, h)
    c.drawRect(skia.Rect(8, 14, w + 10, h + 20), by('#0A0618', .5, bulan=22))
    c.drawRoundRect(r, 4, 4, by(kar_renk('#FBF3E2', '#E8D2A8', eski)))
    c.save()
    c.clipRect(r, True)
    kagit(c, r, .32, 1.6, 2)
    c.drawRect(r, by('#000', .55, shader=rg(w / 2, h / 2, max(w, h) * .72, [('#8A5A2C', 0), ('#8A5A2C', .06), ('#8A5A2C', .55)], [0, .6, 1])))
    if cizgi:
        for y in np.arange(ust, h - 40, satir):
            c.drawLine(40, y, w - 40, y, cz('#7C86B8', 1.6, .35))
        c.drawLine(92, 0, 92, h, cz('#C4574F', 1.8, .35))
    c.drawLine(0, h * .5, w, h * .5, cz('#8A5A2C', 3, .16, bulan=1))
    c.restore()


def el_yazi(c, metin, x, y, boy, p, renk='#2B2A5C', hiza='sol'):
    """soldan sağa yazılarak beliren el yazısı; p 0-1"""
    if p <= 0:
        return
    g = gen(metin, 'el', boy)
    x0 = x - g / 2 if hiza == 'orta' else x
    c.save()
    c.clipRect(skia.Rect(x0 - 10, y - boy * 1.1, x0 - 8 + (g + 24) * cl(p), y + boy * .6))
    yaz(c, metin, x0, y, 'el', boy, renk, 1, hiza='sol')
    c.restore()
