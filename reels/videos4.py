"""Plaka Plaka Türkiye: 04 Ağrı, 05 Amasya, 06 Ankara çizimleri."""
from videos3 import *


def _a(tl, dur, t0=0.0, fade=0.3):
    return clamp((tl - t0) / fade) * out_alpha(tl, dur)


# ------------------------------------------------------------ Ağrı
def mountain_dyn(t_snow=None, t_ark=None, t_glow=None, cy=1250, peak=560, t0=0.0):
    rng = random.Random(7)
    stars = [(rng.uniform(470, 640), rng.uniform(peak + 30, peak + 190), rng.uniform(0, 6.28)) for _ in range(14)]
    L = [(540, peak), (470, peak + 50), (230, peak + 320), (0, peak + 500)]
    R = [(540, peak), (600, peak + 12), (700, peak + 125), (900, peak + 430), (1080, peak + 640)]

    def edge(pts, y):
        for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
            if y0 <= y <= y1:
                return x0 + (x1 - x0) * (y - y0) / max(1e-6, y1 - y0)
        return pts[-1][0]

    def fn(fr, tl, dur):
        a = _a(tl, dur, t0)
        if a <= 0:
            return
        A_ = int(255 * a)
        d = ImageDraw.Draw(fr, 'RGBA')
        d.polygon([(620, cy), (880, peak + 300), (930, peak + 290), (1080, peak + 420), (1080, cy)], fill=(58, 50, 70, A_))
        d.polygon([(0, cy)] + L[::-1] + R[1:] + [(1080, cy)], fill=(78, 66, 92, A_))
        d.polygon([(540, peak), (600, peak + 12), (700, peak + 125), (820, peak + 330), (660, peak + 190), (560, peak + 90)],
                  fill=(62, 52, 76, A_))
        s = 1.0 if t_snow is None else (eo3((tl - t_snow) / 1.0) if tl > t_snow else 0.0)
        if s > 0:
            ys = peak + 30 + 230 * s
            xl, xr = edge(L, ys), edge(R, ys)
            pts = [(x, y) for (x, y) in R if y < ys] + [(xr, ys)]
            n = 8
            for k in range(1, n):
                x = xr - (xr - xl) * k / n
                pts.append((x, ys + (26 if k % 2 else -18) * s))
            pts += [(xl, ys)] + [(x, y) for (x, y) in L[::-1] if y < ys]
            d.polygon(pts, fill=(238, 244, 255, int(A_ * min(1, s * 1.6))))
            d.polygon([(540, peak), (600, peak + 12), (650, peak + 70), (585, peak + 60)], fill=(255, 255, 255, A_))
        d.polygon([(0, cy), (0, cy - 90), (260, cy - 130), (520, cy - 95), (800, cy - 140), (1080, cy - 100), (1080, cy)],
                  fill=(40, 34, 52, A_))
        if t_glow is not None and tl > t_glow:
            g = clamp((tl - t_glow) / 0.4) * a
            for (x, y, ph) in stars:
                tw = 0.5 + 0.5 * math.sin(tl * 5 + ph)
                r = 3 + 5 * tw
                d.line([(x - r * 2, y), (x + r * 2, y)], fill=(255, 255, 255, int(220 * g * tw)), width=2)
                d.line([(x, y - r * 2), (x, y + r * 2)], fill=(255, 255, 255, int(220 * g * tw)), width=2)
        if t_ark is not None and tl > t_ark:
            u = tl - t_ark
            aa = int(255 * clamp(u / 0.3) * out_alpha(tl, dur))
            yy = peak + 230 - 30 * (1 - eo3(u / 0.6))
            cx = 560
            d.polygon([(cx - 150, yy), (cx + 150, yy), (cx + 110, yy + 60), (cx - 110, yy + 60)], fill=(120, 78, 42, aa))
            d.rectangle((cx - 80, yy - 60, cx + 80, yy), fill=(150, 100, 58, aa))
            d.polygon([(cx - 95, yy - 60), (cx + 95, yy - 60), (cx, yy - 115)], fill=(105, 66, 36, aa))
            for k in range(3):
                d.rectangle((cx - 55 + k * 45, yy - 42, cx - 35 + k * 45, yy - 22), fill=(60, 38, 20, aa))
    return Dyn(fn)


def palace_dyn(t0=0.0, cy=1000):
    def fn(fr, tl, dur):
        a = _a(tl, dur, t0)
        if a <= 0:
            return
        A_ = int(255 * a)
        d = ImageDraw.Draw(fr, 'RGBA')
        d.polygon([(0, cy + 260), (0, cy + 120), (300, cy + 40), (780, cy + 30), (1080, cy + 110), (1080, cy + 260)], fill=(96, 70, 52, A_))
        stone, dark = (214, 176, 124, A_), (176, 140, 96, A_)
        base = cy + 50
        d.rectangle((150, base - 230, 930, base), fill=stone)
        for k in range(20):
            x = 150 + k * 39
            d.rectangle((x, base - 252, x + 24, base - 230), fill=stone)
        d.rectangle((640, base - 330, 800, base), fill=dark)
        d.pieslice((620, base - 470, 820, base - 270), 180, 360, fill=(190, 150, 100, A_))
        d.rectangle((700, base - 500, 740, base - 460), fill=(190, 150, 100, A_))
        d.rectangle((860, base - 520, 900, base - 230), fill=stone)
        d.rectangle((852, base - 400, 908, base - 384), fill=dark)
        d.polygon([(856, base - 520), (904, base - 520), (880, base - 600)], fill=(120, 90, 60, A_))
        d.rectangle((330, base - 160, 450, base), fill=dark)
        d.pieslice((330, base - 220, 450, base - 100), 180, 360, fill=dark)
        d.rectangle((358, base - 120, 422, base), fill=(70, 50, 34, A_))
        for wx in range(200, 620, 70):
            if 320 < wx < 460:
                continue
            d.rectangle((wx, base - 170, wx + 26, base - 120), fill=(90, 66, 44, A_))
    return Dyn(fn)


def years_bar_dyn(accent, t0, y0=1120, a_year=1685, b_year=1784, dur_fill=1.4):
    col = hexc(accent)

    def fn(fr, tl, dur):
        a = _a(tl, dur, t0)
        if a <= 0:
            return
        A_ = int(255 * a)
        d = ImageDraw.Draw(fr, 'RGBA')
        x0, x1 = 170, 910
        p = eo3((tl - t0) / dur_fill)
        d.rounded_rectangle((x0, y0 - 10, x1, y0 + 10), radius=10, fill=(255, 255, 255, int(A_ * 0.25)))
        d.rounded_rectangle((x0, y0 - 10, x0 + (x1 - x0) * p, y0 + 10), radius=10, fill=(col[0], col[1], col[2], A_))
        f = font(ANTON, 64)
        atext(fr, (x0 - 10, y0 + 30), str(a_year), f, (255, 255, 255, A_))
        if p > 0.95:
            atext(fr, (x1 - f.getlength(str(b_year)) + 10, y0 + 30), str(b_year), f, (col[0], col[1], col[2], A_))
    return Dyn(fn)


def crater_dyn(accent, t_strike, t_new, cy=930):
    col = hexc(accent)

    def fn(fr, tl, dur):
        a = _a(tl, dur)
        if a <= 0:
            return
        A_ = int(255 * a)
        d = ImageDraw.Draw(fr, 'RGBA')
        d.rectangle((0, cy, W, cy + 330), fill=(92, 80, 64, A_))
        d.ellipse((240, cy + 40, 840, cy + 230), fill=(120, 104, 84, A_))
        d.ellipse((290, cy + 60, 790, cy + 200), fill=(30, 24, 20, A_))
        d.ellipse((330, cy + 110, 750, cy + 200), fill=(18, 14, 12, A_))
        d.polygon([(330, cy + 150), (750, cy + 150), (700, cy + 330), (380, cy + 330)], fill=(18, 14, 12, int(A_ * 0.0)))
        f = font(ANTON, 120)
        t = 'METEOR?'
        x = 540 - f.getlength(t) / 2
        atext(fr, (x, cy - 320), t, f, (255, 255, 255, A_))
        if tl > t_strike:
            p = eo3((tl - t_strike) / 0.4)
            d.line([(x - 10, cy - 240), (x - 10 + (f.getlength(t) + 20) * p, cy - 240)], fill=(235, 60, 60, A_), width=14)
        if tl > t_new:
            u = tl - t_new
            aa = int(255 * clamp(u / 0.25) * out_alpha(tl, dur))
            fz = font(ANTON, int(130 * (0.7 + 0.3 * eback(u / 0.4))))
            t2 = 'OBRUK'
            atext(fr, (540 - fz.getlength(t2) / 2, cy - 170), t2, fz, (col[0], col[1], col[2], aa))
    return Dyn(fn)


# ------------------------------------------------------------ Amasya
def tombs_dyn(accent, t_measure=None, t_river=0.0, t0=0.0, oy=0):
    col = hexc(accent)

    def niche(d, x, y, w, h, A_):
        d.rectangle((x - 18, y - 18, x + w + 18, y + h + 6), fill=(196, 178, 148, A_))
        d.polygon([(x - 26, y - 18), (x + w + 26, y - 18), (x + w / 2, y - 80)], fill=(196, 178, 148, A_))
        d.rectangle((x, y, x + w, y + h), fill=(36, 30, 26, A_))
        d.rectangle((x + w * 0.38, y + h * 0.55, x + w * 0.62, y + h), fill=(20, 16, 14, A_))

    def fn(fr, tl, dur):
        a = _a(tl, dur, t0)
        if a <= 0:
            return
        A_ = int(255 * a)
        hedef = fr
        if oy:
            fr = Image.new('RGBA', (W, H), (0, 0, 0, 0))
        d = ImageDraw.Draw(fr, 'RGBA')
        d.polygon([(0, 1160), (0, 610), (140, 560), (320, 540), (520, 510), (760, 540), (960, 575), (1080, 610), (1080, 1160)],
                  fill=(150, 132, 108, A_))
        d.polygon([(0, 610), (140, 560), (320, 540), (520, 510), (760, 540), (960, 575), (1080, 610), (1080, 650), (0, 660)],
                  fill=(120, 104, 84, A_))
        niche(d, 150, 760, 120, 220, A_)
        niche(d, 420, 660, 200, 330, A_)
        niche(d, 870, 800, 100, 180, A_)
        if tl > t_river:
            ar = int(255 * clamp((tl - t_river) / 0.4) * out_alpha(tl, dur))
            d.rectangle((0, 1160, W, 1260), fill=(52, 118, 150, ar))
            for k in range(6):
                xx = (k * 210 + tl * 60) % (W + 200) - 100
                d.line([(xx, 1205), (xx + 80, 1205)], fill=(200, 230, 245, int(ar * 0.6)), width=4)
            for hx in range(30, 1060, 150):
                hh = 120 + (hx * 13) % 50
                d.rectangle((hx, 1160 - hh, hx + 120, 1160), fill=(240, 228, 205, ar), outline=(110, 70, 45, ar), width=3)
                d.rectangle((hx - 8, 1160 - hh - 14, hx + 128, 1160 - hh), fill=(150, 62, 46, ar))
                d.rectangle((hx + 20, 1160 - hh + 30, hx + 50, 1160 - hh + 70), fill=(90, 150, 200, ar))
                d.rectangle((hx + 70, 1160 - hh + 30, hx + 100, 1160 - hh + 70), fill=(90, 150, 200, ar))
        if t_measure is not None and tl > t_measure:
            p = eo3((tl - t_measure) / 0.8)
            am = int(255 * clamp((tl - t_measure) / 0.3) * out_alpha(tl, dur))
            x = 650
            top, bot = 600, 990
            yy = bot - (bot - top) * p
            d.line([(x, bot), (x, yy)], fill=(col[0], col[1], col[2], am), width=6)
            d.line([(x - 14, yy), (x + 14, yy)], fill=(col[0], col[1], col[2], am), width=6)
            d.line([(x - 14, bot), (x + 14, bot)], fill=(col[0], col[1], col[2], am), width=6)
            atext(fr, (x + 16, (top + bot) / 2 - 50), f'{int(round(15 * p))} m', font(ANTON, 88), (col[0], col[1], col[2], am))
        if oy:
            comp(hedef, fr, 0, oy)
    return Dyn(fn)


def apple_dyn(cx=540, cy=800, r=170, t0=0.0):
    def fn(fr, tl, dur):
        u = tl - t0
        if u <= 0:
            return
        a = clamp(u / 0.25) * out_alpha(tl, dur)
        A_ = int(255 * a)
        s = 0.7 + 0.3 * eback(u / 0.45)
        R = r * s
        d = ImageDraw.Draw(fr, 'RGBA')
        box = (cx - R * 1.05, cy - R, cx + R * 1.05, cy + R * 1.02)
        d.pieslice(box, 90, 270, fill=(212, 40, 52, A_))
        d.pieslice(box, 270, 450, fill=(130, 196, 64, A_))
        d.ellipse((cx - R * 0.5, cy - R * 0.75, cx - R * 0.15, cy - R * 0.35), fill=(255, 255, 255, int(A_ * 0.35)))
        d.line([(cx, cy - R * 0.9), (cx + R * 0.1, cy - R * 1.3)], fill=(100, 66, 36, A_), width=max(4, int(R * 0.08)))
        d.ellipse((cx + R * 0.12, cy - R * 1.4, cx + R * 0.62, cy - R * 1.12), fill=(70, 160, 60, A_))
    return Dyn(fn)


def paper_dyn(accent, t_stamp, cx=540, cy=760):
    col = hexc(accent)

    def fn(fr, tl, dur):
        a = _a(tl, dur)
        if a <= 0:
            return
        A_ = int(255 * a)
        d = ImageDraw.Draw(fr, 'RGBA')
        w, h = 520, 600
        d.rectangle((cx - w / 2 + 12, cy - h / 2 + 14, cx + w / 2 + 12, cy + h / 2 + 14), fill=(0, 0, 0, int(A_ * 0.35)))
        d.rectangle((cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2), fill=(244, 236, 214, A_))
        f = font(POPB, 34)
        atext(fr, (cx - f.getlength('TAMİM') / 2, cy - h / 2 + 40), 'TAMİM', f, (60, 40, 30, A_))
        for k in range(11):
            y = cy - h / 2 + 120 + k * 40
            ww = w - 100 - (60 if k % 3 == 2 else 0)
            d.line([(cx - w / 2 + 50, y), (cx - w / 2 + 50 + ww, y)], fill=(120, 100, 80, int(A_ * 0.7)), width=5)
        if tl > t_stamp:
            u = tl - t_stamp
            sa = int(220 * clamp(u / 0.15) * out_alpha(tl, dur))
            s = 1.4 - 0.4 * eo3(u / 0.25)
            R = 110 * s
            sx, sy = cx + 120, cy + 170
            d.ellipse((sx - R, sy - R * 0.62, sx + R, sy + R * 0.62), outline=(col[0], col[1], col[2], sa), width=8)
            fz = font(ANTON, int(46 * s))
            t = '22.06.1919'
            atext(fr, (sx - fz.getlength(t) / 2, sy - 30 * s), t, fz, (col[0], col[1], col[2], sa))
    return Dyn(fn)


# ------------------------------------------------------------ Ankara
def coin_dyn(cx=540, cy=760, R=210, t0=0.0):
    def anchor(d, x, y, s, c):
        w = max(6, int(16 * s))
        d.ellipse((x - 26 * s, y - 150 * s, x + 26 * s, y - 98 * s), outline=c, width=w)
        d.line([(x, y - 100 * s), (x, y + 110 * s)], fill=c, width=w)
        d.line([(x - 70 * s, y - 50 * s), (x + 70 * s, y - 50 * s)], fill=c, width=w)
        d.arc((x - 110 * s, y - 20 * s, x + 110 * s, y + 130 * s), 20, 160, fill=c, width=w)
        for sgn in (-1, 1):
            ax = x + sgn * 104 * s
            ay = y + 86 * s
            d.polygon([(ax, ay - 34 * s), (ax + sgn * 20 * s, ay + 6 * s), (ax - sgn * 22 * s, ay)], fill=c)

    def fn(fr, tl, dur):
        u = tl - t0
        if u <= 0:
            return
        a = clamp(u / 0.25) * out_alpha(tl, dur)
        A_ = int(255 * a)
        spin = abs(math.cos(min(1.0, u / 0.9) * math.pi * 2)) if u < 0.9 else 1.0
        sx = max(0.08, spin)
        d = ImageDraw.Draw(fr, 'RGBA')
        d.ellipse((cx - R * sx, cy - R, cx + R * sx, cy + R), fill=(214, 168, 72, A_), outline=(150, 108, 36, A_), width=10)
        d.ellipse((cx - (R - 30) * sx, cy - R + 30, cx + (R - 30) * sx, cy + R - 30), outline=(240, 205, 120, A_), width=5)
        if sx > 0.6:
            anchor(d, cx, cy + 14, 1.0 * sx, (120, 82, 26, A_))
    return Dyn(fn)


def temple_dyn(accent, t_text=None, cy=1060):
    col = hexc(accent)

    def fn(fr, tl, dur):
        a = _a(tl, dur)
        if a <= 0:
            return
        A_ = int(255 * a)
        d = ImageDraw.Draw(fr, 'RGBA')
        stone = (214, 200, 172, A_)
        d.rectangle((120, cy, 960, cy + 50), fill=(180, 165, 138, A_))
        d.rectangle((180, cy - 430, 900, cy), fill=(196, 182, 152, A_))
        d.polygon([(140, cy - 430), (940, cy - 430), (540, cy - 590)], fill=stone)
        d.polygon([(200, cy - 445), (880, cy - 445), (540, cy - 570)], fill=(190, 176, 148, A_))
        d.rectangle((140, cy - 450, 940, cy - 420), fill=stone)
        for k in range(6):
            x = 200 + k * 128
            d.rectangle((x, cy - 420, x + 44, cy), fill=stone)
            d.rectangle((x - 8, cy - 420, x + 52, cy - 404), fill=(230, 218, 192, A_))
        if t_text is not None and tl > t_text:
            p = clamp((tl - t_text) / 1.6)
            rows = 9
            for r in range(rows):
                if r / rows > p:
                    break
                y = cy - 380 + r * 38
                for seg in range(5):
                    xs = 262 + seg * 128
                    d.line([(xs, y), (xs + 70, y)], fill=(col[0], col[1], col[2], int(A_ * 0.9)), width=6)
    return Dyn(fn)


def animals_dyn(t_list=(0.2, 0.6, 1.0), y=800):
    items = [('\U0001F410', 'keçi', 250), ('\U0001F408', 'kedi', 540), ('\U0001F407', 'tavşan', 830)]

    def fn(fr, tl, dur):
        oa = out_alpha(tl, dur)
        f = font(POPB, 44)
        for (ch, lab, x), t0 in zip(items, t_list):
            u = tl - t0
            if u <= 0:
                continue
            a = clamp(u / 0.25) * oa
            s = 0.6 + 0.4 * eback(u / 0.4)
            im = emoji_img(ch, int(220 * s))
            bob = 8 * math.sin(tl * 2.4 + x)
            comp(fr, with_alpha(im, a), x - im.width / 2, y - im.height / 2 + bob)
            atext(fr, (x - f.getlength(lab) / 2, y + 140), lab, f, (255, 255, 255, int(255 * a)))
    return Dyn(fn)


def anitkabir_dyn(cy=1080):
    def fn(fr, tl, dur):
        a = _a(tl, dur)
        if a <= 0:
            return
        A_ = int(255 * a)
        d = ImageDraw.Draw(fr, 'RGBA')
        stone = (226, 214, 190, A_)
        for k in range(4):
            d.rectangle((90 - k * 20, cy + k * 22, 990 + k * 20, cy + (k + 1) * 22), fill=(200 - k * 10, 188 - k * 10, 162 - k * 10, A_))
        d.rectangle((150, cy - 70, 930, cy), fill=(206, 194, 168, A_))
        d.rectangle((190, cy - 400, 890, cy - 70), fill=(196, 184, 158, A_))
        for k in range(10):
            x = 200 + k * 76
            d.rectangle((x, cy - 380, x + 34, cy - 70), fill=stone)
        d.rectangle((170, cy - 450, 910, cy - 380), fill=stone)
        d.rectangle((160, cy - 466, 920, cy - 450), fill=(236, 226, 204, A_))
        px = 540
        d.rectangle((px - 4, cy - 640, px + 4, cy - 466), fill=(220, 220, 220, A_))
        wave = math.sin(tl * 4)
        fl = [(px + 4, cy - 640), (px + 150, cy - 640 + 8 * wave), (px + 150, cy - 545 + 8 * wave), (px + 4, cy - 553)]
        d.polygon(fl, fill=(227, 10, 23, A_))
        d.ellipse((px + 40, cy - 625 + 4 * wave, px + 92, cy - 573 + 4 * wave), fill=(255, 255, 255, A_))
        d.ellipse((px + 54, cy - 621 + 4 * wave, px + 100, cy - 577 + 4 * wave), fill=(227, 10, 23, A_))
        sx, sy = px + 112, cy - 598 + 4 * wave
        pts = []
        for k in range(10):
            ang = -math.pi / 2 + k * math.pi / 5
            rr = 15 if k % 2 == 0 else 6
            pts.append((sx + rr * math.cos(ang), sy + rr * math.sin(ang)))
        d.polygon(pts, fill=(255, 255, 255, A_))
    return Dyn(fn)


# ------------------------------------------------------------ kanca (açılış) kalıbı
def kanca_scene(dur, gorsel, satirlar, ac, kod, ad, t_plaka, metin_y=490, plaka_y=1420, boyut=116):
    """Her bölümün açılışı: 0. saniyede soru/şok yazısı + en güçlü görsel, plaka sesle birlikte sonradan.
    gorsel: 0. saniyede görünen bir çizim (t0 negatif verilmeli), ör. mountain_dyn(..., t0=-0.3)."""
    return Scene(dur, [gorsel,
                       A(satirlar, metin_y, -0.2, boyut, ac, sfx='whoosh'),
                       El(plate(kod, ad, 480), 540, plaka_y, t_plaka, 'pop', sfx='pop')])
