import math, functools
import numpy as np
from PIL import Image, ImageDraw
from engine import *

FLAG = '\U0001F1F9\U0001F1F7'


def A(lines, y, t0=0.0, size=150, accent='#FFFFFF', anim='pop', sfx=None, x=540, maxw=900, lh=1.2):
    return El(text_img(lines, ANTON, size, accent=accent, lh=lh, maxw=maxw), x, y, t0, anim, sfx=sfx)


def B(lines, y, t0=0.0, size=58, accent='#FFFFFF', anim='up', x=540, maxw=900, box=False, sfx=None):
    return El(text_img(lines, POPB, size, accent=accent, lh=1.2, maxw=maxw, box=box), x, y, t0, anim, sfx=sfx)


def M(lines, y, t0=0.0, size=42, accent='#FFFFFF', anim='up', x=540, maxw=900, alpha=215):
    return El(text_img(lines, POPM, size, accent=accent, lh=1.3, maxw=maxw, alpha=alpha), x, y, t0, anim)


def E(ch, y, size=170, t0=0.0, anim='pop', idle='float', x=540, sfx=None):
    return El(emoji_img(ch, size), x, y, t0, anim, idle=idle, sfx=sfx)


def chip(text, accent, y=430, t0=0.0):
    return El(add_shadow(pill(text, accent, '#111111', size=34), blur=8, off=4, op=0.4), 540, y, t0, 'pop', d=0.35)


def cta(accent, q_lines, emoji_ch, action):
    return Scene(3.6, [
        B(q_lines, 600, 0.0, 62, accent=accent),
        E(emoji_ch, 870, 150, 0.35, sfx='pop'),
        A(action, 1040, 0.55, 110, accent=accent),
        El(follow_btn(), 540, 1230, 0.9, 'pop', idle='pulse', sfx='pop'),
        M('Her gün yeni bir bilgi', 1355, 1.1, 38),
    ])


# ------------------------------------------------------------ custom drawings
@functools.lru_cache(None)
def disc_img(r):
    s = r * 2
    yy, xx = np.mgrid[0:s, 0:s]
    d = np.sqrt((xx - s * 0.38) ** 2 + (yy - s * 0.35) ** 2) / s
    c = np.clip(1 - d * 1.25, 0, 1)[..., None]
    lo, hi = np.array([70, 82, 100]), np.array([236, 242, 250])
    arr = (lo * (1 - c) + hi * c).astype(np.uint8)
    im = Image.fromarray(arr, 'RGB').convert('RGBA')
    m = Image.new('L', (s, s), 0)
    ImageDraw.Draw(m).ellipse((0, 0, s - 1, s - 1), fill=255)
    im.putalpha(m)
    dr = ImageDraw.Draw(im)
    dr.ellipse((r * 0.18, r * 0.18, s - r * 0.18, s - r * 0.18), outline=(40, 50, 66, 120), width=4)
    f = font(POPB, int(r * 0.55))
    tw = f.getlength('N1')
    dr.text((r - tw / 2, r - r * 0.42), 'N1', font=f, fill=(40, 50, 66, 210))
    return add_shadow(im, blur=18, off=12, op=0.5)


def implant(accent):
    cx, cy, r = 540, 720, 130
    glow = blob(accent, 640, 0.55)

    def fn(fr, tl, dur):
        oa = out_alpha(tl, dur)
        p = eback(tl / 0.5)
        comp(fr, with_alpha(glow, clamp(tl / 0.4) * oa), cx - 320, cy - 320)
        d = ImageDraw.Draw(fr, 'RGBA')
        grow = eo3((tl - 0.3) / 1.2)
        col = hexc(accent)
        for i in range(18):
            sx, sy = cx + r * 0.9 * math.cos(math.radians(30 + i * 120 / 17)), cy + r * 0.9 * math.sin(math.radians(30 + i * 120 / 17))
            pts = []
            L = 170 * grow
            for k in range(14):
                q = k / 13 * L
                bx = sx + (i - 8.5) * 9 * (q / 170)
                pts.append((bx + 10 * math.sin(q * 0.04 + tl * 3 + i), sy + q))
            if L > 2:
                d.line(pts, fill=(col[0], col[1], col[2], int(200 * oa)), width=3, joint='curve')
                ex, ey = pts[-1]
                d.ellipse((ex - 4, ey - 4, ex + 4, ey + 4), fill=(255, 255, 255, int(230 * oa)))
        im = disc_img(r)
        s = clamp(0.4 + 0.6 * p, 0, 1.2)
        im2 = im.resize((int(im.width * s), int(im.height * s)), Image.BILINEAR)
        comp(fr, with_alpha(im2, clamp(tl / 0.2) * oa), cx - im2.width / 2, cy - im2.height / 2)
    return Dyn(fn)


def people(accent, n=32, cols=8, top=930, t0=0.6):
    col = hexc(accent)

    def fn(fr, tl, dur):
        oa = out_alpha(tl, dur)
        d = ImageDraw.Draw(fr, 'RGBA')
        sx = 540 - (cols - 1) * 104 / 2
        for i in range(n):
            u = tl - t0 - i * 0.04
            if u <= 0:
                continue
            s = eback(u / 0.3)
            a = int(255 * clamp(u / 0.12) * oa)
            x = sx + (i % cols) * 104
            y = top + (i // cols) * 112
            c = (col[0], col[1], col[2], a) if i < 30 else (255, 255, 255, a)
            hr = 17 * s
            d.ellipse((x - hr, y - 30 * s - hr, x + hr, y - 30 * s + hr), fill=c)
            d.rounded_rectangle((x - 29 * s, y - 8 * s, x + 29 * s, y + 34 * s), radius=int(20 * s) + 1, fill=c)
    return Dyn(fn)


def stamp_img(text, color):
    f = font(ANTON, 96)
    tw = int(f.getlength(text))
    w, h = tw + 220, 170
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    c = hexc(color)
    d.rounded_rectangle((6, 6, w - 7, h - 7), radius=30, outline=c, width=10)
    d.text((50, 18), text, font=f, fill=c)
    x0 = 70 + tw
    d.line([(x0, 88), (x0 + 30, 118), (x0 + 88, 52)], fill=c, width=16, joint='curve')
    im = im.rotate(-7, resample=Image.BICUBIC, expand=True)
    return add_shadow(im, blur=10, off=6, op=0.45)


def signal(accent, t0=0.5):
    col = hexc(accent)

    def fn(fr, tl, dur):
        oa = out_alpha(tl, dur)
        d = ImageDraw.Draw(fr, 'RGBA')
        vis = clamp((tl - t0) / 0.3) * oa
        for row in range(3):
            y0 = 690 + row * 36
            for k in range(9):
                ph = (k / 9 + tl * 0.8) % 1
                x = 350 + ph * 380
                y = y0 + 12 * math.sin(ph * 12 + row)
                a = int(255 * vis * math.sin(ph * math.pi))
                d.ellipse((x - 7, y - 7, x + 7, y + 7), fill=(col[0], col[1], col[2], a))
    return Dyn(fn)


def ruler(accent, value, maxv=300, t0=0.3, dur_count=1.3, x=118, y0=1380, y1=480):
    col = hexc(accent)
    ppc = (y0 - y1) / maxv
    lab = font(POPM, 26)

    def fn(fr, tl, dur):
        oa = out_alpha(tl, dur)
        d = ImageDraw.Draw(fr, 'RGBA')
        va = int(255 * oa * clamp(tl / 0.3))
        d.rounded_rectangle((x - 30, y1 - 20, x + 30, y0 + 10), radius=14, fill=(255, 255, 255, int(va * 0.12)))
        v = value * eo3((tl - t0) / dur_count)
        yt = y0 - v * ppc
        d.rounded_rectangle((x - 22, yt, x + 22, y0), radius=10, fill=(col[0], col[1], col[2], int(va * 0.9)))
        for cm in range(0, maxv + 1, 10):
            yy = y0 - cm * ppc
            big = cm % 50 == 0
            d.line([(x + 30, yy), (x + (52 if big else 42), yy)], fill=(255, 255, 255, int(va * (0.9 if big else 0.5))), width=3 if big else 2)
            if big:
                d.text((x + 60, yy - 17), str(cm), font=lab, fill=(255, 255, 255, int(va * 0.7)))
        d.line([(x - 40, yt), (x + 56, yt)], fill=(255, 255, 255, va), width=4)
    return Dyn(fn)


def counter(fmt, target, y, t0, dur_c, size, accent, x=540, sfx=None):
    cache = {}

    def fn(fr, tl, dur):
        if tl < t0:
            return
        v = target * eo3((tl - t0) / dur_c)
        s = fmt(v)
        if s not in cache:
            cache[s] = text_img(s, ANTON, size, color=accent, maxw=760)
        im = cache[s]
        p = (tl - t0) / 0.35
        sc = 0.7 + 0.3 * eback(p)
        a = clamp(p * 2.5) * out_alpha(tl, dur)
        im2 = im.resize((int(im.width * sc), int(im.height * sc)), Image.BILINEAR) if abs(sc - 1) > 0.004 else im
        comp(fr, with_alpha(im2, a), x - im2.width / 2, y - im2.height / 2)
    return Dyn(fn, sfx=sfx, t0=t0)


def heights(accent):
    base, top, maxv = 1240, 520, 320
    ppc = (base - top) / maxv
    cols = [('Kapı', 200, '#9AA4B2', 'door'), ('Rumeysa', 215.16, accent, 'person'),
            ('Sultan', 251, accent, 'person'), ('Basket potası', 305, '#FF7A1A', 'hoop')]
    xs = [180, 410, 640, 860]
    lf, vf = font(POPB, 34), font(ANTON, 50)

    def fn(fr, tl, dur):
        oa = out_alpha(tl, dur)
        d = ImageDraw.Draw(fr, 'RGBA')
        for cm in (100, 200, 300):
            yy = base - cm * ppc
            for xx in range(70, 1010, 26):
                d.line([(xx, yy), (xx + 12, yy)], fill=(255, 255, 255, int(70 * oa)), width=2)
        d.line([(60, base), (1020, base)], fill=(255, 255, 255, int(200 * oa)), width=4)
        for i, ((name, v, c, kind), x) in enumerate(zip(cols, xs)):
            u = tl - 0.3 - i * 0.35
            if u <= 0:
                continue
            g = eo3(u / 0.7)
            hpx = v * ppc * g
            a = int(255 * clamp(u / 0.15) * oa)
            cc = hexc(c)
            col = (cc[0], cc[1], cc[2], a)
            ytop = base - hpx
            if kind == 'door':
                d.rounded_rectangle((x - 62, ytop, x + 62, base), radius=8, fill=(cc[0], cc[1], cc[2], int(a * 0.9)))
                d.rectangle((x - 48, ytop + 14, x + 48, base), outline=(30, 34, 40, int(a * 0.5)), width=3)
                d.ellipse((x + 26, base - hpx * 0.48 - 7, x + 40, base - hpx * 0.48 + 7), fill=(40, 40, 40, a))
            elif kind == 'person':
                hr = hpx * 0.07
                d.ellipse((x - hr, ytop, x + hr, ytop + 2 * hr), fill=col)
                bw = hpx * 0.13
                d.rounded_rectangle((x - bw, ytop + 2.25 * hr, x + bw, ytop + hpx * 0.56), radius=int(bw * 0.6) + 1, fill=col)
                lw = bw * 0.42
                d.rounded_rectangle((x - bw + 2, ytop + hpx * 0.5, x - bw + 2 + lw * 1.6, base), radius=int(lw * 0.6) + 1, fill=col)
                d.rounded_rectangle((x + bw - 2 - lw * 1.6, ytop + hpx * 0.5, x + bw - 2, base), radius=int(lw * 0.6) + 1, fill=col)
            else:
                xp, xb = x + 60, x - 6
                d.rectangle((xp - 8, ytop - 70, xp + 8, base), fill=(200, 205, 215, a))
                d.rectangle((xb, ytop - 64, xp, ytop - 52), fill=(200, 205, 215, a))
                d.rectangle((xb - 6, ytop - 110, xb + 6, ytop + 24), fill=(255, 255, 255, a))
                d.ellipse((xb - 96, ytop - 7, xb - 6, ytop + 9), outline=col, width=7)
                for k in range(5):
                    nx = xb - 90 + k * 20
                    d.line([(nx, ytop + 6), (xb - 51 + (nx - xb + 51) * 0.6, ytop + 62)], fill=(255, 255, 255, int(a * 0.7)), width=2)
            if g > 0.98:
                vt = f'{v:g}'.replace('.', ',') if v != 215.16 else '215'
                tw = vf.getlength(vt)
                lx = x - 74 if kind == 'hoop' else x
                d.text((lx - tw / 2, ytop - (78 if kind == 'hoop' else 70)), vt, font=vf, fill=(255, 255, 255, a))
            tw = lf.getlength(name)
            d.text((x - tw / 2, base + 18), name, font=lf, fill=(255, 255, 255, a))
    return Dyn(fn)


@functools.lru_cache(None)
def sun_disc(r):
    s = r * 2
    yy, xx = np.mgrid[0:s, 0:s]
    d = np.sqrt((xx - s * 0.42) ** 2 + (yy - s * 0.4) ** 2) / r
    c = np.clip(1 - d * 0.75, 0, 1)[..., None]
    lo, hi = np.array([255, 120, 20]), np.array([255, 240, 160])
    arr = (lo * (1 - c) + hi * c).astype(np.uint8)
    im = Image.fromarray(arr, 'RGB').convert('RGBA')
    m = Image.new('L', (s, s), 0)
    ImageDraw.Draw(m).ellipse((0, 0, s - 1, s - 1), fill=255)
    im.putalpha(m)
    return im


def draw_sun(fr, cx, cy, r, tl, a):
    if a <= 0.01 or r < 2:
        return
    g = blob('#FF8A1F', int(r * 4.4), 0.7)
    comp(fr, with_alpha(g, a), cx - g.width / 2, cy - g.height / 2)
    d = ImageDraw.Draw(fr, 'RGBA')
    for i in range(12):
        ang = tl * 0.6 + i * math.pi / 6
        L = r * (1.45 + 0.1 * math.sin(tl * 4 + i))
        p1 = (cx + math.cos(ang - 0.12) * r * 1.08, cy + math.sin(ang - 0.12) * r * 1.08)
        p2 = (cx + math.cos(ang) * L, cy + math.sin(ang) * L)
        p3 = (cx + math.cos(ang + 0.12) * r * 1.08, cy + math.sin(ang + 0.12) * r * 1.08)
        d.polygon([p1, p2, p3], fill=(255, 196, 60, int(220 * a)))
    sd = sun_disc(int(r))
    comp(fr, with_alpha(sd, a), cx - sd.width / 2, cy - sd.height / 2)


@functools.lru_cache(None)
def earth_img(r):
    s = r * 2
    yy, xx = np.mgrid[0:s, 0:s]
    d = np.sqrt((xx - s * 0.38) ** 2 + (yy - s * 0.35) ** 2) / s
    c = np.clip(1 - d * 1.3, 0, 1)[..., None]
    lo, hi = np.array([12, 60, 150]), np.array([90, 180, 255])
    arr = (lo * (1 - c) + hi * c).astype(np.uint8)
    im = Image.fromarray(arr, 'RGB').convert('RGBA')
    dr = ImageDraw.Draw(im, 'RGBA')
    for (ex, ey, ew, eh) in [(0.18, 0.2, 0.35, 0.28), (0.55, 0.45, 0.3, 0.4), (0.25, 0.62, 0.22, 0.2), (0.62, 0.12, 0.2, 0.15)]:
        dr.ellipse((ex * s, ey * s, (ex + ew) * s, (ey + eh) * s), fill=(70, 190, 110, 235))
    m = Image.new('L', (s, s), 0)
    ImageDraw.Draw(m).ellipse((0, 0, s - 1, s - 1), fill=255)
    im.putalpha(m)
    return add_shadow(im, blur=10, off=6, op=0.4)


def photon_scene_dyn(start=0.5, travel=2.4):
    sx, ex, y = 210, 880, 600
    def fn(fr, tl, dur):
        oa = out_alpha(tl, dur)
        a = clamp(tl / 0.25) * oa
        draw_sun(fr, sx, y, 95, tl, a)
        e = earth_img(52)
        comp(fr, with_alpha(e, a), ex - e.width / 2, y - e.height / 2)
        d = ImageDraw.Draw(fr, 'RGBA')
        for xx in range(sx + 150, ex - 70, 28):
            d.line([(xx, y), (xx + 12, y)], fill=(255, 255, 255, int(90 * a)), width=3)
        p = eo3((tl - start) / travel) if tl > start else 0
        if 0 < p < 0.995:
            px = sx + 120 + p * (ex - 70 - sx - 120)
            for k in range(16):
                tx = px - k * 9
                rr = 13 - k * 0.7
                d.ellipse((tx - rr, y - rr, tx + rr, y + rr), fill=(255, 235, 150, int(220 * a * (1 - k / 16))))
            d.ellipse((px - 16, y - 16, px + 16, y + 16), fill=(255, 255, 255, int(255 * a)))
    return Dyn(fn)


def orbit_dyn(t0=0.6):
    cx, cy, R = 540, 1060, 170
    def fn(fr, tl, dur):
        oa = out_alpha(tl, dur)
        a = clamp((tl - t0) / 0.3) * oa
        if a <= 0:
            return
        e = earth_img(95)
        comp(fr, with_alpha(e, a), cx - e.width / 2, cy - e.height / 2)
        d = ImageDraw.Draw(fr, 'RGBA')
        d.ellipse((cx - R, cy - R * 0.42, cx + R, cy + R * 0.42), outline=(255, 255, 255, int(70 * a)), width=2)
        for k in range(26):
            ang = (tl - k * 0.012) * 2 * math.pi * 1.6
            x, y = cx + R * math.cos(ang), cy + R * 0.42 * math.sin(ang)
            if math.sin(ang) < 0 and abs(math.cos(ang)) < 0.55:
                continue
            rr = 12 - k * 0.4
            d.ellipse((x - rr, y - rr, x + rr, y + rr), fill=(255, 230, 140, int(240 * a * (1 - k / 26))))
    return Dyn(fn)


def sun_static(cx=540, cy=640, r=140, vanish=None, start=0.0):
    def fn(fr, tl, dur):
        oa = out_alpha(tl, dur)
        a = clamp((tl - start) / 0.3) * oa
        rr = r * (0.6 + 0.4 * eback((tl - start) / 0.5))
        if vanish is not None:
            q = clamp((tl - vanish) / 0.35)
            rr *= (1 - q)
            if q > 0:
                d = ImageDraw.Draw(fr, 'RGBA')
                w = clamp((tl - vanish) / 0.7)
                ring = r * (1 + 0.7 * eo3(w))
                d.ellipse((cx - ring, cy - ring, cx + ring, cy + ring), outline=(255, 210, 120, int(220 * (1 - w) * oa)), width=6)
                for k in range(36):
                    if k % 2:
                        continue
                    a0 = k * 10
                    d.arc((cx - r, cy - r, cx + r, cy + r), a0, a0 + 10, fill=(255, 255, 255, int(120 * q * oa)), width=3)
        draw_sun(fr, cx, cy, rr, tl, a)
    return Dyn(fn)


def row(ch, name, val, y, t0, accent):
    return [El(emoji_img(ch, 120), 190, y, t0, 'pop', sfx='pop'),
            leftalign(El(text_img(name, POPB, 46, maxw=640, align='left'), 0, y - 48, t0 + 0.1, 'left'), 280),
            leftalign(El(text_img(val, ANTON, 92, color=accent, maxw=640, align='left'), 0, y + 34, t0 + 0.18, 'left'), 280)]


def leftalign(el, x0=300):
    el.cx = x0 + el.img.width / 2
    return el


# ------------------------------------------------------------ the three videos
def v_neuralink():
    ac = '#3DE8FF'
    s = [
        Scene(3.2, [chip('GÜNCEL • TEKNOLOJİ', ac, 400, -0.3),
                    E('\U0001F9E0', 600, 190, -0.25, idle='pulse'),
                    A(["ELON MUSK'IN", 'BEYİN ÇİPİNE', '*BÜYÜK ONAY!*'], 950, -0.2, 150, ac, sfx='pop'),
                    M('ABD Gıda ve İlaç Dairesi (FDA) • 25 Kasım 2026', 1265, 0.6, 36)]),
        Scene(4.6, [B('Neuralink nedir?', 420, 0.0, 66, ac),
                    implant(ac),
                    B(['Beyne takılan, *madeni para*', 'boyutunda bir çip'], 1105, 0.5, 56, ac),
                    M(['Felçli hastaların sadece düşünerek', 'bilgisayar kullanmasını sağlıyor'], 1290, 0.9, 40)]),
        Scene(4.2, [counter(lambda v: f'{int(v)}+', 30, 560, 0.0, 0.9, 300, ac, sfx='ding'),
                    B('kişiye implant takıldı', 790, 0.3, 58),
                    people(ac, top=950, t0=0.5),
                    M('ABD, Kanada ve İngiltere’deki çalışmalarda', 1390, 1.3, 36)]),
        Scene(4.6, [A('LINK', 560, 0.0, 250, ac, sfx='pop'),
                    El(stamp_img('FDA ONAYI', '#3DFF9E'), 540, 820, 0.45, 'stamp', sfx='thump'),
                    B(['ABD’de beyin implantı için', 'ilk *pivotal* klinik çalışma'], 1050, 0.8, 54, ac),
                    M(['Pivotal: satış başvurusundan önceki', 'büyük ve kilit test aşaması'], 1250, 1.3, 38)]),
        Scene(4.2, [B('Kimler katılacak?', 420, 0.0, 66, ac),
                    E('\U0001F9E0', 720, 150, 0.15, idle='float', x=240),
                    signal(ac),
                    E('\U0001F4BB', 720, 150, 0.35, idle='float', x=840),
                    B(['Ağır felç yaşayan', '*ALS* hastaları'], 975, 0.5, 62, ac),
                    M(['Amaç: telefonu ve bilgisayarı', 'sadece düşünerek kullanmak'], 1175, 0.9, 40),
                    M('Katılımcılar 24 aya kadar takip edilecek', 1330, 1.4, 34, alpha=190)]),
        Scene(3.6, [E('⚠', 620, 170, 0.0, idle='pulse', sfx='pop'),
                    A('AMA DİKKAT!', 850, 0.15, 150, '#FFD23F', anim='pop'),
                    B(['Bu henüz bir *satış onayı* değil'], 1030, 0.45, 50, '#FFD23F'),
                    M(['Cihaz hâlâ deneysel; sadece', 'klinik çalışmalarda kullanılıyor'], 1180, 0.8, 40)]),
        cta(ac, ['Sence 10 yıl sonra beyin', 'çipleri telefon kadar', 'yaygın olur mu?'], '\U0001F447', 'YORUMA YAZ'),
    ]
    return Video('neuralink', 'Neuralink', ('#050A1C', '#0F2350'), ('#1FB6FF', '#6A5CFF', '#00E0C6'), ac, s,
                 {'bpm': 100, 'chords': [[57, 60, 64], [53, 57, 60], [48, 52, 55], [55, 59, 62]]})


def v_guinness():
    ac = '#FFC83D'
    s = [
        Scene(3.2, [chip('GUINNESS REKORLARI', ac, 400, -0.3),
                    E('\U0001F3C6', 590, 180, -0.25, idle='float'),
                    A(['DÜNYANIN EN UZUN', 'ERKEĞİ VE KADINI', '*AYNI ÜLKEDEN!*'], 930, -0.2, 140, ac, sfx='pop'),
                    E(FLAG, 1235, 150, 0.7, idle='float', sfx='ding')]),
        Scene(4.2, [ruler(ac, 251),
                    leftalign(chip('YAŞAYAN EN UZUN ERKEK', ac, 520, 0.0), 260),
                    counter(lambda v: f'{int(round(v))} cm', 251, 720, 0.25, 1.3, 220, ac, x=600),
                    B('Sultan Kösen', 940, 0.5, 74, x=600, maxw=760),
                    M('Mardin', 1040, 0.7, 46, x=600),
                    M(['Rekoru 2011’de Ankara’da', 'yeniden ölçülerek doğrulandı'], 1200, 1.1, 36, x=600, maxw=760)]),
        Scene(4.2, [ruler(ac, 215.16),
                    leftalign(chip('YAŞAYAN EN UZUN KADIN', ac, 520, 0.0), 260),
                    counter(lambda v: f'{v:.2f} cm'.replace('.', ','), 215.16, 720, 0.25, 1.3, 190, ac, x=600),
                    B('Rumeysa Gelgi', 940, 0.5, 74, x=600, maxw=760),
                    M('Karabük, Safranbolu', 1040, 0.7, 46, x=600),
                    M(['2021’de Guinness tarafından', '“yaşayan en uzun kadın” seçildi'], 1200, 1.1, 36, x=600, maxw=760)]),
        Scene(5.0, [B('Yan yana koyalım:', 400, 0.0, 60, ac), heights(ac)]),
        Scene(4.2, [E('✨', 560, 150, 0.0, sfx='pop'),
                    A('ÇOK NADİR!', 760, 0.1, 160, ac),
                    B(['Guinness’e göre aynı unvanın', 'erkek ve kadın rekortmenlerinin', 'aynı ülkeden olması', 'tarihte çok nadir görülür'], 1030, 0.4, 48),
                    E(FLAG, 1290, 120, 0.9, sfx='ding')]),
        Scene(4.2, [chip('BONUS', ac, 420, 0.0),
                    A('5', 620, 0.1, 260, ac, sfx='ding'),
                    B(['Rumeysa Gelgi’nin sahip olduğu', 'Guinness rekoru sayısı'], 850, 0.35, 48),
                    E('\U0001F590', 1050, 110, 0.8, sfx='pop'),
                    B(['Sultan Kösen ise *en büyük eller*', 'rekorunun da sahibi'], 1215, 0.95, 46, ac)]),
        cta(ac, ['Sen kaç santimsin?', 'En uzunu yorumlarda', 'bulalım!'], '\U0001F447', 'YORUMA YAZ'),
    ]
    return Video('guinness', 'Guinness', ('#1C0507', '#4A0C12'), ('#E30A17', '#FF8A00', '#B8002E'), ac, s,
                 {'bpm': 104, 'chords': [[48, 52, 55], [55, 59, 62], [57, 60, 64], [53, 57, 60]]})


def v_gunes():
    ac = '#FFA62B'
    s = [
        Scene(3.2, [chip('FİZİK & UZAY', ac, 400, -0.3),
                    sun_static(540, 625, 100, start=-0.35),
                    A(['ŞU AN GÖRDÜĞÜN', 'GÜNEŞ, *8 DAKİKA*', 'ÖNCEKİ GÜNEŞ!'], 1040, -0.2, 136, ac, sfx='pop'),
                    M('Nasıl mı? Hemen anlatalım.', 1330, 0.7, 40)]),
        Scene(4.2, [B('Işık saniyede yaklaşık', 450, 0.0, 54),
                    counter(lambda v: f"{int(round(v / 1000)) * 1000:,} km".replace(',', '.'), 300000, 610, 0.15, 1.0, 190, ac),
                    orbit_dyn(),
                    B(['Dünya’nın çevresini', '*1 saniyede 7,5 kez* dolaşır'], 1320, 0.8, 52, ac)]),
        Scene(4.6, [photon_scene_dyn(),
                    M('Güneş', 760, 0.2, 38, x=210), M('Dünya', 760, 0.2, 38, x=880),
                    counter(lambda v: f'{int(v) // 60} dk {int(v) % 60:02d} sn', 500, 940, 0.5, 2.4, 150, ac),
                    B(['Güneş ışığı bize', '*8 dakika 20 saniyede* ulaşır'], 1140, 1.2, 54, ac),
                    M('Aradaki mesafe: yaklaşık 150 milyon km', 1320, 1.7, 36)]),
        Scene(5.0, [B('Daha uzağa bakalım:', 420, 0.0, 60, ac)]
              + row('\U0001F319', 'Ay', '1,3 saniye', 620, 0.3, ac)
              + row('⭐', 'En yakın yıldız', '4,2 yıl', 860, 0.8, ac)
              + row('\U0001F30C', 'Andromeda Galaksisi', '2,5 milyon yıl', 1100, 1.3, ac)
              + [M(['Andromeda’nın ışığı yola çıktığında', 'Dünya’da henüz modern insan yoktu'], 1330, 2.1, 36)]),
        Scene(4.6, [sun_static(540, 590, 110, vanish=1.0),
                    B(['Peki Güneş aniden', 'yok olsaydı?'], 850, 0.1, 60),
                    A(['8 DAKİKA BOYUNCA', '*FARK ETMEZDİK!*'], 1080, 1.2, 116, ac, sfx='ding'),
                    M(['Çünkü ışık da kütle çekimi de', 'ışık hızıyla yayılır'], 1300, 1.8, 38)]),
        Scene(3.4, [E('\U0001F52D', 600, 180, 0.0, sfx='pop'),
                    A(['GÖKYÜZÜNE BAKMAK', '= *GEÇMİŞE* BAKMAK'], 900, 0.2, 126, ac),
                    M(['Gördüğün her yıldız aslında', 'onun geçmişteki hâli'], 1130, 0.7, 42)]),
        cta(ac, ['Bunu bilmeyen bir', 'arkadaşına gönder!'], '\U0001F4E9', 'PAYLAŞ'),
    ]
    return Video('gunes', 'Güneş', ('#0A0620', '#26103A'), ('#FF7A1A', '#FF3D7F', '#5A3DFF'), ac, s,
                 {'bpm': 92, 'chords': [[50, 53, 57], [46, 50, 53], [53, 57, 60], [48, 52, 55]]})


VIDEOS = {'neuralink': v_neuralink, 'guinness': v_guinness, 'gunes': v_gunes}
