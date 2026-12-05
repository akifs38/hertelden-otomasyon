"""Plaka Plaka Türkiye: 01 Adana, 02 Adıyaman, 03 Afyonkarahisar."""
from videos2 import *
from videos2_vo import durs, cta2

SERIES = 'PLAKA PLAKA TÜRKİYE'


_TXT = {}


def atext(fr, xy, text, f, rgba):
    a = rgba[3] if len(rgba) > 3 else 255
    if a <= 3:
        return
    key = (text, id(f), rgba[:3])
    if key not in _TXT:
        l, t, r, b = f.getbbox(text)
        im = Image.new('RGBA', (r + 4, b + 4), (0, 0, 0, 0))
        ImageDraw.Draw(im).text((0, 0), text, font=f, fill=tuple(rgba[:3]) + (255,))
        _TXT[key] = im
    comp(fr, with_alpha(_TXT[key], a / 255), xy[0], xy[1])


def plate(code, name, w=640):
    h = 150
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, w - 1, h - 1), radius=18, fill=(250, 250, 250, 255), outline=(20, 20, 20, 255), width=6)
    d.rounded_rectangle((6, 6, 86, h - 7), radius=12, fill=(20, 60, 170, 255))
    f = font(POPB, 34)
    d.text((46 - f.getlength('TR') / 2, h - 58), 'TR', font=f, fill=(255, 255, 255, 255))
    t = f'{code} {name}'
    size = 104
    while font(ANTON, size).getlength(t) > w - 130:
        size -= 4
    fa = font(ANTON, size)
    asc, desc = fa.getmetrics()
    d.text((100 + (w - 110 - fa.getlength(t)) / 2, (h - asc - desc * 0.35) / 2 - 4), t, font=fa, fill=(20, 20, 20, 255))
    return add_shadow(im, blur=14, off=8, op=0.5)


def progress81(n, accent, y=840, t0=0.6):
    col = hexc(accent)

    def fn(fr, tl, dur):
        oa = out_alpha(tl, dur)
        a = clamp((tl - t0 + 0.4) / 0.3) * oa
        if a <= 0:
            return
        d = ImageDraw.Draw(fr, 'RGBA')
        x0, w, g = 96, 9, 2
        for i in range(81):
            x = x0 + i * (w + g)
            filled = i < n - 1 or (i == n - 1 and tl > t0)
            if i == n - 1 and tl > t0:
                k = eback((tl - t0) / 0.4)
                hh = 26 + 18 * k
            else:
                hh = 26
            c = (col[0], col[1], col[2], int(255 * a)) if filled else (255, 255, 255, int(55 * a))
            d.rounded_rectangle((x, y - hh / 2, x + w, y + hh / 2), radius=3, fill=c)
        t = f'{n}/81'
        f = font(POPB, 34)
        atext(fr, (540 - f.getlength(t) / 2, y + 34), t, f, (255, 255, 255, int(220 * a)))
    return Dyn(fn)


def hook_scene(dur, code, name, lines, ac, sub=None, t_sub=1.2, emoji=None):
    items = [chip(SERIES, ac, 400, -0.3),
             El(plate(code, name), 540, 560, -0.25, 'pop', sfx='pop'),
             A(lines, 930, -0.1, 128, ac)]
    if sub:
        items.append(M(sub, 1250, t_sub, 40))
    if emoji:
        items.append(E(emoji, 1250, 120, t_sub, sfx='pop'))
    return Scene(dur, items)


def series_cta(dur, n, next_code, next_name, ac, t_q=2.6, t_follow=3.4):
    return Scene(dur, [B('Sıradaki il:', 450, 0.0, 54),
                       El(plate(next_code, next_name, 600), 540, 590, 0.15, 'pop', sfx='pop'),
                       progress81(n, ac, 790, 0.6),
                       B(['Senin ilin kaçıncı sırada?', '*Yorumlara yaz!*'], 1000, t_q, 56, ac),
                       El(follow_btn(), 540, 1215, t_follow, 'pop', idle='pulse', sfx='pop'),
                       M('Her gün yeni bir il', 1340, t_follow + 0.3, 38)])


# ------------------------------------------------------------ Adana drawings
def tablet_dyn(cx=540, cy=700):
    rng = random.Random(5)
    marks = []
    for r in range(6):
        x = cx - 170
        while x < cx + 160:
            w = rng.choice([14, 20, 26])
            marks.append((r, x, w, rng.random() < 0.5))
            x += w + rng.randint(8, 16)

    def fn(fr, tl, dur):
        oa = out_alpha(tl, dur)
        s = 0.6 + 0.4 * eback(tl / 0.45)
        a = int(255 * clamp(tl / 0.25) * oa)
        d = ImageDraw.Draw(fr, 'RGBA')
        w, h = 210 * s, 160 * s
        d.rounded_rectangle((cx - w + 12, cy - h + 16, cx + w + 12, cy + h + 16), radius=40, fill=(0, 0, 0, int(a * 0.35)))
        d.rounded_rectangle((cx - w, cy - h, cx + w, cy + h), radius=40, fill=(201, 160, 107, a), outline=(140, 100, 60, a), width=6)
        k = clamp((tl - 0.4) / 1.2)
        n = int(len(marks) * k)
        for (r, x, ww, kind) in marks[:n]:
            yy = cy - 105 * s + r * 40 * s
            xx = cx + (x - cx) * s
            d.polygon([(xx, yy), (xx + ww * 0.45 * s, yy - 9 * s), (xx + ww * 0.45 * s, yy + 9 * s)], fill=(110, 75, 40, a))
            d.line([(xx + ww * 0.4 * s, yy), (xx + ww * s, yy + (6 if kind else 0) * s)], fill=(110, 75, 40, a), width=max(2, int(4 * s)))
    return Dyn(fn)


def bridge_dyn(t_walk=1.0):
    y_deck, y_water = 840, 990

    def fn(fr, tl, dur):
        oa = out_alpha(tl, dur)
        a = int(255 * clamp(tl / 0.3) * oa)
        d = ImageDraw.Draw(fr, 'RGBA')
        d.rectangle((0, y_water - 30, W, y_water + 110), fill=(40, 110, 170, a))
        for k in range(12):
            xx = (k * 110 + tl * 40) % (W + 100) - 50
            d.arc((xx, y_water + 20, xx + 70, y_water + 44), 200, 340, fill=(170, 210, 240, a), width=3)
        d.rectangle((20, y_deck, 1060, y_deck + 36), fill=(196, 170, 128, a))
        d.rectangle((20, y_deck - 22, 1060, y_deck), fill=(176, 150, 110, a))
        span = 1040 / 7
        for i in range(7):
            x0 = 20 + i * span
            d.rectangle((x0, y_deck + 36, x0 + span, y_water - 10), fill=(196, 170, 128, a))
            d.pieslice((x0 + 14, y_deck + 70, x0 + span - 14, y_water + 130), 180, 360, fill=(40, 110, 170, a))
            d.ellipse((x0 + 14, y_deck + 70, x0 + span - 14, y_water + 130), outline=(150, 125, 90, a), width=4)
        d.rectangle((0, y_water - 4, W, y_water + 110), fill=(40, 110, 170, a))
        for k in range(16):
            xx = 20 + k * 66
            d.line([(xx, y_deck - 22), (xx, y_deck + 36)], fill=(160, 135, 98, a), width=2)
        if tl > t_walk:
            q = tl - t_walk
            for j, (sp, ph, kind) in enumerate([(70, 0, 'p'), (55, 300, 'p'), (110, 600, 'b'), (60, 820, 'p'), (95, 150, 'b')]):
                x = (ph + q * sp * (1 if j % 2 == 0 else -1)) % 1100 - 20
                yb = y_deck - 22
                if kind == 'p':
                    d.ellipse((x - 7, yb - 46, x + 7, yb - 32), fill=(255, 255, 255, a))
                    d.rounded_rectangle((x - 6, yb - 32, x + 6, yb - 6), radius=5, fill=(255, 255, 255, a))
                    sw = 6 * math.sin(q * 9 + j)
                    d.line([(x, yb - 8), (x - 5 + sw, yb)], fill=(255, 255, 255, a), width=4)
                    d.line([(x, yb - 8), (x + 5 - sw, yb)], fill=(255, 255, 255, a), width=4)
                else:
                    d.ellipse((x - 26, yb - 22, x - 6, yb - 2), outline=(255, 230, 120, a), width=4)
                    d.ellipse((x + 6, yb - 22, x + 26, yb - 2), outline=(255, 230, 120, a), width=4)
                    d.line([(x - 16, yb - 12), (x, yb - 26), (x + 16, yb - 12)], fill=(255, 230, 120, a), width=4)
                    d.ellipse((x - 6, yb - 50, x + 6, yb - 38), fill=(255, 230, 120, a))
    return Dyn(fn)


def viaduct_dyn(accent, t_measure=None, t_train=None, train_dur=4.0):
    y_deck, y_floor = 640, 1180
    col = hexc(accent)
    cache = {}

    def fn(fr, tl, dur):
        oa = out_alpha(tl, dur)
        a = int(255 * clamp(tl / 0.3) * oa)
        d = ImageDraw.Draw(fr, 'RGBA')
        d.polygon([(0, 560), (120, 600), (200, 760), (300, 1000), (380, 1180), (0, 1180)], fill=(30, 70, 45, a))
        d.polygon([(1080, 540), (960, 600), (880, 780), (790, 1000), (720, 1180), (1080, 1180)], fill=(30, 70, 45, a))
        d.rectangle((0, y_floor, W, y_floor + 30), fill=(24, 56, 36, a))
        piers = [150, 300, 450, 600, 750, 900]
        for i, x in enumerate(piers):
            top = y_deck + 30
            bot = y_floor if 250 < x < 850 else (y_deck + 200 + abs(540 - x) * 0.3)
            d.polygon([(x - 18, top), (x + 18, top), (x + 30, bot), (x - 30, bot)], fill=(170, 150, 120, a))
        for i in range(len(piers) - 1):
            x0, x1 = piers[i], piers[i + 1]
            d.arc((x0, y_deck + 20, x1, y_deck + 160), 180, 360, fill=(150, 130, 100, a), width=10)
        d.rectangle((60, y_deck, 1020, y_deck + 30), fill=(130, 110, 85, a))
        for k in range(60, 1020, 24):
            d.line([(k, y_deck - 14), (k, y_deck)], fill=(90, 80, 70, a), width=3)
        d.line([(60, y_deck - 14), (1020, y_deck - 14)], fill=(90, 80, 70, a), width=3)
        if t_measure is not None and tl > t_measure:
            p = eo3((tl - t_measure) / 1.2)
            x = 1030
            yb = y_floor
            yt = yb - (yb - y_deck) * p
            d.line([(x, yb), (x, yt)], fill=(col[0], col[1], col[2], a), width=6)
            d.polygon([(x - 14, yt + 18), (x + 14, yt + 18), (x, yt)], fill=(col[0], col[1], col[2], a))
            t = f'{int(round(98 * p))} m'
            if t not in cache:
                cache[t] = text_img(t, ANTON, 96, color=accent)
            im = cache[t]
            comp(fr, with_alpha(im, a / 255), 900 - im.width / 2, y_deck - 150)
        if t_train is not None and tl > t_train:
            q = (tl - t_train) / train_dur
            x = -560 + q * (W + 700)
            yb = y_deck - 14
            for k in range(5):
                cx = x + k * 112
                c = (200, 40, 40, a) if k == 4 else (60, 70, 90, a)
                d.rounded_rectangle((cx, yb - 64, cx + 104, yb - 8), radius=10, fill=c)
                for wx in range(3):
                    d.rectangle((cx + 12 + wx * 30, yb - 54, cx + 32 + wx * 30, yb - 38), fill=(255, 230, 150, a))
                d.ellipse((cx + 14, yb - 16, cx + 34, yb + 4), fill=(30, 30, 30, a))
                d.ellipse((cx + 70, yb - 16, cx + 90, yb + 4), fill=(30, 30, 30, a))
            for s_ in range(4):
                sx = x + 4 * 112 + 60 - s_ * 50
                rr = 14 + s_ * 8
                d.ellipse((sx - rr, yb - 90 - s_ * 18 - rr, sx + rr, yb - 90 - s_ * 18 + rr), fill=(230, 230, 230, int(a * (0.5 - s_ * 0.1))))
    return Dyn(fn)


def kebab_dyn(cy=700):
    def fn(fr, tl, dur):
        oa = out_alpha(tl, dur)
        a = int(255 * clamp(tl / 0.3) * oa)
        p = eo3(tl / 0.6)
        d = ImageDraw.Draw(fr, 'RGBA')
        x0 = 140 - 300 * (1 - p)
        d.line([(x0, cy), (x0 + 800, cy)], fill=(210, 210, 220, a), width=10)
        d.rounded_rectangle((x0 + 640, cy - 30, x0 + 780, cy + 30), radius=12, fill=(120, 80, 50, a))
        d.rounded_rectangle((x0 + 60, cy - 46, x0 + 600, cy + 46), radius=46, fill=(150, 70, 40, a))
        for k in range(8):
            xx = x0 + 110 + k * 62
            d.line([(xx, cy - 40), (xx + 26, cy + 40)], fill=(90, 40, 20, a), width=6)
        for k in range(10):
            xx = x0 + 90 + k * 52
            d.ellipse((xx - 5, cy - 30 + (k % 3) * 18, xx + 5, cy - 20 + (k % 3) * 18), fill=(200, 40, 30, a))
    return Dyn(fn)


def salgam_dyn(cx=330, cy=1160, t0=0.0):
    def fn(fr, tl, dur):
        if tl < t0:
            return
        oa = out_alpha(tl, dur)
        a = int(255 * clamp((tl - t0) / 0.3) * oa)
        fill = eo3((tl - t0) / 0.9)
        d = ImageDraw.Draw(fr, 'RGBA')
        top, bot = cy - 110, cy + 110
        d.polygon([(cx - 70, top), (cx + 70, top), (cx + 55, bot), (cx - 55, bot)], fill=(255, 255, 255, int(a * 0.25)), outline=(255, 255, 255, a))
        lvl = bot - (bot - top - 20) * fill
        k = (lvl - top) / (bot - top)
        hw = 70 - 15 * k
        d.polygon([(cx - hw + 4, lvl), (cx + hw - 4, lvl), (cx + 51, bot - 4), (cx - 51, bot - 4)], fill=(120, 20, 70, a))
        d.line([(cx - 70, top), (cx + 70, top)], fill=(255, 255, 255, a), width=5)
    return Dyn(fn)


# ------------------------------------------------------------ Adıyaman drawings
def castle_hill_dyn(rock=(70, 55, 40), t0=0.0, cy=860, label=None):
    def fn(fr, tl, dur):
        oa = out_alpha(tl, dur)
        a = int(255 * clamp((tl - t0) / 0.3) * oa)
        if a <= 0:
            return
        d = ImageDraw.Draw(fr, 'RGBA')
        base = cy + 240
        d.polygon([(80, base), (260, cy + 40), (380, cy - 60), (560, cy - 110), (720, cy - 50), (840, cy + 60), (1000, base)], fill=(rock[0], rock[1], rock[2], a))
        d.polygon([(380, cy - 60), (560, cy - 110), (720, cy - 50), (640, cy - 20), (470, cy - 30)], fill=(min(255, rock[0] + 40), min(255, rock[1] + 35), min(255, rock[2] + 30), a))
        wy = cy - 110
        d.rectangle((420, wy - 90, 700, wy + 10), fill=(180, 160, 130, a))
        for k in range(8):
            xx = 420 + k * 36
            d.rectangle((xx, wy - 112, xx + 20, wy - 90), fill=(180, 160, 130, a))
        for tx in (400, 690):
            d.rectangle((tx, wy - 150, tx + 50, wy + 10), fill=(165, 145, 115, a))
            for k in range(3):
                d.rectangle((tx + k * 18, wy - 168, tx + k * 18 + 12, wy - 150), fill=(165, 145, 115, a))
        d.rectangle((545, wy - 50, 575, wy + 10), fill=(60, 45, 30, a))
        for hx in range(110, 980, 60):
            hh = 30 + (hx * 7) % 30
            d.rectangle((hx, base - hh, hx + 46, base), fill=(230, 220, 200, int(a * 0.9)))
            d.polygon([(hx - 4, base - hh), (hx + 50, base - hh), (hx + 23, base - hh - 20)], fill=(170, 70, 50, a))
    return Dyn(fn)


def nemrut_dyn(t_sun=None, cy=1150):
    def fn(fr, tl, dur):
        oa = out_alpha(tl, dur)
        a = clamp(tl / 0.3) * oa
        if t_sun is not None and tl > t_sun:
            q = eo3((tl - t_sun) / 2.5)
            draw_sun(fr, 760, 900 - 330 * q, 70, tl, a * clamp((tl - t_sun) / 0.4))
        A_ = int(255 * a)
        d = ImageDraw.Draw(fr, 'RGBA')
        d.polygon([(0, cy), (0, 900), (160, 820), (330, 700), (470, 610), (560, 590), (650, 615), (800, 720), (950, 800), (1080, 860), (1080, cy)], fill=(80, 58, 40, A_))
        d.polygon([(470, 610), (560, 590), (650, 615), (600, 640), (520, 640)], fill=(120, 92, 66, A_))
        d.polygon([(470, 612), (650, 616), (560, 500)], fill=(170, 150, 125, A_))
        rng = random.Random(3)
        for _ in range(70):
            x = rng.uniform(490, 630)
            y = rng.uniform(520, 612)
            if abs(x - 560) < (y - 500) * 0.8:
                d.ellipse((x - 2, y - 2, x + 2, y + 2), fill=(120, 100, 80, A_))
        d.rectangle((0, cy, W, cy + 30), fill=(60, 42, 28, A_))
    return Dyn(fn)


def heads_dyn(accent, t_measure=1.5):
    col = hexc(accent)

    def head(d, x, base, s, a, hat=True):
        w, h = 120 * s, 150 * s
        d.rounded_rectangle((x - w / 2, base - h, x + w / 2, base), radius=int(40 * s), fill=(186, 168, 140, a))
        if hat:
            d.polygon([(x - w * 0.55, base - h + 10 * s), (x + w * 0.55, base - h + 10 * s), (x + 10 * s, base - h - 120 * s), (x - 10 * s, base - h - 120 * s)], fill=(170, 150, 122, a))
        d.line([(x - 30 * s, base - h * 0.62), (x - 10 * s, base - h * 0.62)], fill=(110, 95, 75, a), width=max(2, int(5 * s)))
        d.line([(x + 10 * s, base - h * 0.62), (x + 30 * s, base - h * 0.62)], fill=(110, 95, 75, a), width=max(2, int(5 * s)))
        d.line([(x, base - h * 0.6), (x - 6 * s, base - h * 0.4), (x + 4 * s, base - h * 0.38)], fill=(110, 95, 75, a), width=max(2, int(4 * s)))
        d.line([(x - 18 * s, base - h * 0.24), (x + 18 * s, base - h * 0.24)], fill=(110, 95, 75, a), width=max(2, int(4 * s)))

    def fn(fr, tl, dur):
        oa = out_alpha(tl, dur)
        d = ImageDraw.Draw(fr, 'RGBA')
        base = 1100
        d.rectangle((0, base, W, base + 40), fill=(90, 70, 50, int(255 * oa * clamp(tl / 0.3))))
        for i, (x, s, hat) in enumerate([(240, 1.25, True), (560, 1.55, True), (880, 1.2, False)]):
            u = tl - i * 0.2
            if u <= 0:
                continue
            a = int(255 * clamp(u / 0.3) * oa)
            head(d, x, base - 6 * (1 - eo3(u / 0.4)), s, a, hat)
        if tl > t_measure:
            a = int(255 * clamp((tl - t_measure) / 0.3) * oa)
            px = 730
            d.ellipse((px - 11, base - 170, px + 11, base - 148), fill=(255, 255, 255, a))
            d.rounded_rectangle((px - 12, base - 146, px + 12, base - 70), radius=8, fill=(255, 255, 255, a))
            d.line([(px - 6, base - 72), (px - 8, base)], fill=(255, 255, 255, a), width=8)
            d.line([(px + 6, base - 72), (px + 8, base)], fill=(255, 255, 255, a), width=8)
            p = eo3((tl - t_measure) / 0.8)
            top = base - 232 * p
            d.line([(400, base), (400, top)], fill=(col[0], col[1], col[2], a), width=6)
            d.line([(386, top), (414, top)], fill=(col[0], col[1], col[2], a), width=6)
            atext(fr, (345, top - 96), '2 m+', font(ANTON, 72), (col[0], col[1], col[2], a))
            atext(fr, (px - 60, base + 50), 'insan', font(POPM, 30), (255, 255, 255, int(a * 0.8)))
    return Dyn(fn)


def badge_img(top, mid, bottom, accent):
    s = 360
    im = Image.new('RGBA', (s, s), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    c = hexc(accent)
    d.ellipse((6, 6, s - 6, s - 6), fill=(20, 20, 30, 230), outline=c, width=10)
    d.ellipse((34, 34, s - 34, s - 34), outline=(255, 255, 255, 180), width=3)
    for t, f, y in [(top, font(POPB, 30), 92), (mid, font(ANTON, 110), 132), (bottom, font(POPB, 30), 262)]:
        d.text((s / 2 - f.getlength(t) / 2, y), t, font=f, fill=(255, 255, 255, 255) if t != mid else c)
    return add_shadow(im, blur=14, off=8, op=0.5)


def cendere_dyn(accent, t_measure=1.6):
    col = hexc(accent)
    cache = {}

    def fn(fr, tl, dur):
        oa = out_alpha(tl, dur)
        a = int(255 * clamp(tl / 0.3) * oa)
        d = ImageDraw.Draw(fr, 'RGBA')
        y_deck, y_water = 760, 1150
        d.polygon([(0, 700), (180, 740), (300, 900), (360, 1150), (0, 1150)], fill=(110, 85, 60, a))
        d.polygon([(1080, 700), (900, 740), (780, 900), (720, 1150), (1080, 1150)], fill=(110, 85, 60, a))
        d.rectangle((0, y_water, W, y_water + 60), fill=(50, 120, 160, a))
        d.rectangle((100, y_deck - 20, 980, y_deck + 40), fill=(205, 180, 140, a))
        cx_, cy_, Ro, Ri = 540, 1100, 280, 238
        pts = [(260, y_deck + 40), (820, y_deck + 40), (820, cy_)]
        for k in range(41):
            th = 2 * math.pi - k / 40 * math.pi
            pts.append((cx_ + Ro * math.cos(th), cy_ + Ro * math.sin(th)))
        pts.append((260, cy_))
        d.polygon(pts, fill=(205, 180, 140, a))
        d.arc((cx_ - Ro, cy_ - Ro, cx_ + Ro, cy_ + Ro), 180, 360, fill=(185, 160, 122, a), width=Ro - Ri)
        for k in range(1, 12):
            th = math.pi + k / 12 * math.pi
            d.line([(cx_ + Ri * math.cos(th), cy_ + Ri * math.sin(th)), (cx_ + Ro * math.cos(th), cy_ + Ro * math.sin(th))], fill=(150, 125, 95, a), width=3)
        for cx in (180, 260, 880):
            d.rectangle((cx - 16, y_deck - 180, cx + 16, y_deck - 20), fill=(215, 195, 160, a))
            d.rectangle((cx - 24, y_deck - 196, cx + 24, y_deck - 180), fill=(215, 195, 160, a))
        if tl > t_measure:
            p = eo3((tl - t_measure) / 1.0)
            y = 1060
            x0, x1 = 540 - 238 * p, 540 + 238 * p
            d.line([(x0, y), (x1, y)], fill=(col[0], col[1], col[2], a), width=6)
            d.line([(x0, y - 16), (x0, y + 16)], fill=(255, 255, 255, a), width=4)
            d.line([(x1, y - 16), (x1, y + 16)], fill=(255, 255, 255, a), width=4)
            t = f'{int(round(34 * p))} m'
            if t not in cache:
                cache[t] = text_img(t, ANTON, 96, color=accent)
            im = cache[t]
            comp(fr, with_alpha(im, a / 255), 540 - im.width / 2, y - im.height - 4)
    return Dyn(fn)


# ------------------------------------------------------------ Afyon drawings
def word_tiles_dyn(accent, t_merge=4.0, t_words=None):
    words = [('AFYON', 'haşhaş'), ('KARA', 'siyah'), ('HİSAR', 'kale')]
    col = hexc(accent)

    def fn(fr, tl, dur):
        oa = out_alpha(tl, dur)
        d = ImageDraw.Draw(fr, 'RGBA')
        f = font(ANTON, 110)
        fs = font(POPB, 34)
        merge = eo3((tl - t_merge) / 0.8) if tl > t_merge else 0
        widths = [f.getlength(w) + 60 * (1 - merge) + 4 for w, _ in words]
        gap = 24
        g = gap * (1 - merge)
        total = sum(widths) + g * 2
        if total > 1000:
            sc = 1000 / total
        else:
            sc = 1
        x = 540 - total * sc / 2
        y = 720
        for i, ((w, sub), ww) in enumerate(zip(words, widths)):
            u = tl - (t_words[i] if t_words else 0.3 + i * 0.9)
            if u <= 0:
                x += (ww + g) * sc
                continue
            a = int(255 * clamp(u / 0.25) * oa)
            dy = 40 * (1 - eo3(u / 0.4))
            bw = ww * sc
            fill = (col[0], col[1], col[2], a) if merge < 0.5 else (255, 255, 255, a)
            d.rounded_rectangle((x, y - 80 * sc + dy, x + bw, y + 80 * sc + dy), radius=int(22 * sc), fill=(255, 255, 255, int(a * (1 - merge) * 0.12)), outline=(255, 255, 255, int(a * (1 - merge))), width=4)
            fz = font(ANTON, int(110 * sc))
            atext(fr, (x + (bw - fz.getlength(w)) / 2, y - 66 * sc + dy), w, fz, (col[0], col[1], col[2], a))
            sa = int(a * (1 - merge))
            atext(fr, (x + (bw - fs.getlength(sub)) / 2, y + 100 + dy), sub, fs, (255, 255, 255, sa))
            x += (ww + g) * sc
    return Dyn(fn)


def sign_dyn(accent, t_flip=2.6):
    def fn(fr, tl, dur):
        oa = out_alpha(tl, dur)
        a = int(255 * clamp(tl / 0.3) * oa)
        d = ImageDraw.Draw(fr, 'RGBA')
        flip = clamp((tl - t_flip) / 0.5)
        text = 'AFYON' if flip < 0.5 else 'AFYONKARAHİSAR'
        sx = abs(math.cos(flip * math.pi))
        w = 820 * max(0.05, sx)
        cy = 760
        d.rectangle((530, cy + 120, 550, cy + 420), fill=(170, 170, 180, a))
        d.rounded_rectangle((540 - w / 2, cy - 120, 540 + w / 2, cy + 120), radius=18, fill=(20, 70, 170, a), outline=(255, 255, 255, a), width=8)
        if sx > 0.3:
            size = 130
            while font(ANTON, size).getlength(text) > w - 80 and size > 30:
                size -= 4
            f = font(ANTON, size)
            asc, desc = f.getmetrics()
            atext(fr, (540 - f.getlength(text) / 2, cy - (asc + desc * 0.3) / 2 - 6), text, f, (255, 255, 255, a))
    return Dyn(fn)


def kocatepe_dyn(t_sun=0.3):
    def fn(fr, tl, dur):
        oa = out_alpha(tl, dur)
        a = clamp(tl / 0.3) * oa
        q = eo3((tl - t_sun) / 3.0) if tl > t_sun else 0
        g = blob('#FF9A3C', 1200, 0.6)
        comp(fr, with_alpha(g, a * q), -60, 520 - 300 * q)
        draw_sun(fr, 640, 1120 - 230 * q, 80, tl, a * clamp((tl - t_sun) / 0.3))
        d = ImageDraw.Draw(fr, 'RGBA')
        A_ = int(255 * a)
        d.polygon([(0, 1260), (0, 1060), (200, 1000), (360, 920), (470, 890), (600, 920), (780, 1020), (1080, 1080), (1080, 1260)], fill=(25, 22, 30, A_))
        d.polygon([(0, 1260), (0, 1140), (300, 1100), (640, 1140), (1080, 1120), (1080, 1260)], fill=(15, 12, 20, A_))
    return Dyn(fn)


def food_dyn():
    def fn(fr, tl, dur):
        oa = out_alpha(tl, dur)
        d = ImageDraw.Draw(fr, 'RGBA')
        items = [(260, 0.2), (540, 0.6), (820, 1.0)]
        for i, (cx, t0) in enumerate(items):
            u = tl - t0
            if u <= 0:
                continue
            a = int(255 * clamp(u / 0.25) * oa)
            s = 0.6 + 0.4 * eback(u / 0.4)
            cy = 760
            if i == 0:
                d.pieslice((cx - 110 * s, cy - 80 * s, cx + 110 * s, cy + 100 * s), 0, 180, fill=(80, 120, 190, a))
                d.ellipse((cx - 110 * s, cy - 20 * s, cx + 110 * s, cy + 30 * s), fill=(250, 245, 230, a))
                for k in range(5):
                    d.arc((cx - 80 * s + k * 30 * s, cy - 10 * s, cx - 40 * s + k * 30 * s, cy + 14 * s), 180, 360, fill=(230, 220, 195, a), width=3)
            elif i == 1:
                d.arc((cx - 110 * s, cy - 110 * s, cx + 110 * s, cy + 110 * s), 200, 520, fill=(130, 45, 35, a), width=int(46 * s))
                for k in range(8):
                    ang = math.radians(200 + k * 38)
                    x, y = cx + math.cos(ang) * 110 * s, cy + math.sin(ang) * 110 * s
                    d.ellipse((x - 5, y - 5, x + 5, y + 5), fill=(240, 220, 200, a))
            else:
                for (dx, dy, c) in [(-60, 20, (255, 180, 200)), (10, 30, (255, 240, 240)), (-20, -50, (255, 160, 190)), (60, -20, (255, 230, 235))]:
                    x, y = cx + dx * s, cy + dy * s
                    hs = 44 * s
                    d.rounded_rectangle((x - hs, y - hs, x + hs, y + hs), radius=10, fill=(c[0], c[1], c[2], a))
                    for k in range(6):
                        d.ellipse((x - hs + 10 + (k * 23) % 70, y - hs + 8 + (k * 37) % 70, x - hs + 15 + (k * 23) % 70, y - hs + 13 + (k * 37) % 70), fill=(255, 255, 255, a))
        f = font(POPB, 40)
        for (cx, t0), lab in zip(items, ['kaymak', 'sucuk', 'lokum']):
            if tl > t0 + 0.2:
                aa = int(255 * clamp((tl - t0 - 0.2) / 0.3) * oa)
                atext(fr, (cx - f.getlength(lab) / 2, 920), lab, f, (255, 255, 255, aa))
    return Dyn(fn)


# ------------------------------------------------------------ videos
ADANA_B = [0, 5.2, 12.0, 21.0, 27.0, 31.4, 36.0, 41.5]
ADIY_B = [0, 4.6, 11.0, 16.6, 20.2, 26.6, 33.4, 39.0]
AFY_B = [0, 5.6, 10.6, 18.0, 23.2, 30.0, 33.0, 38.6]


def v_adana(b=ADANA_B, c=None, key='il01_adana'):
    c = c or {}
    ac = '#FFB547'
    d = durs(b)
    s = [
        hook_scene(d[0], '01', 'ADANA', ["JAMES BOND'UN", 'TREN SAHNESİ', '*BURADA* ÇEKİLDİ!'], ac,
                   sub='Plaka 01 • Çukurova', t_sub=c.get('h', 2.0)),
        Scene(d[1], [B('Adana adı çok eski', 420, 0.0, 56), tablet_dyn(540, 700),
                     B(['Hitit tabletlerinde', '*Adaniya* diye geçiyor'], 990, c.get('n1', 1.0), 54, ac),
                     counter(lambda v: f'~{int(round(v / 100)) * 100:,} YIL'.replace(',', '.'), 3500, 1200, c.get('n2', 3.6), 1.2, 130, ac, sfx='ding')]),
        Scene(d[2], [A('TAŞKÖPRÜ', 440, 0.0, 120, ac), M('Roma döneminden kalma', 545, 0.5, 40),
                     bridge_dyn(c.get('walk', 5.5)),
                     B(['Dünyada hâlâ kullanılan', '*en eski köprülerden* biri'], 1230, c.get('t1', 2.6), 52, ac),
                     M('Bugün sadece yayalar ve bisikletliler geçiyor', 1380, c.get('t2', 5.6), 34)]),
        Scene(d[3], [chip('1912 • KARAİSALI', ac, 400, 0.0), B('Varda Köprüsü', 490, 0.2, 60),
                     viaduct_dyn(ac, t_measure=c.get('m', 3.0)),
                     M(['Demiryolu için yapıldı', 'Uzunluğu yaklaşık 172 metre'], 1300, c.get('v2', 1.6), 38)]),
        Scene(d[4], [E('\U0001F3AC', 430, 110, 0.0, sfx='pop'),
                     viaduct_dyn(ac, t_train=0.2, train_dur=d[4] - 0.2),
                     B(['James Bond’un *Skyfall* (2012)', 'tren kovalamacası bu köprüde çekildi'], 1300, 0.4, 44, ac)]),
        Scene(d[5], [A('ADANA KEBABI', 450, 0.0, 120, ac), kebab_dyn(700),
                     B(['Coğrafi işaretle *tescilli*'], 900, c.get('k1', 0.9), 54, ac),
                     salgam_dyn(330, 1150, c.get('k2', 2.6)),
                     leftalign(El(text_img(['Adana şalgamı', '*da öyle!*'], POPB, 52, accent='#D85AA8', align='left', lh=1.15), 0, 1150, c.get('k2', 2.6) + 0.2, 'left'), 450)]),
        series_cta(d[6], 1, '02', 'ADIYAMAN', ac, c.get('q', 2.4), c.get('f', 3.4)),
    ]
    return Video(key, 'Adana', ('#1A0905', '#4A170A'), ('#FF6A00', '#E30A17', '#FFB000'), ac, s,
                 {'bpm': 100, 'chords': [[57, 60, 64], [55, 59, 62], [53, 57, 60], [52, 56, 59]]})


def v_adiyaman(b=ADIY_B, c=None, key='il02_adiyaman'):
    c = c or {}
    ac = '#FFC76B'
    d = durs(b)
    s = [
        Scene(d[0], [chip(SERIES, ac, 400, -0.3), El(plate('02', 'ADIYAMAN'), 540, 560, -0.25, 'pop', sfx='pop'),
                     A(['DAĞIN TEPESİNDE', '*2000 YILLIK*', 'DEV HEYKELLER!'], 930, -0.1, 128, ac),
                     M('Plaka 02 • Nemrut Dağı', 1250, c.get('h', 2.0), 40)]),
        Scene(d[1], [B(['Eski adı: *Hısn-ı Mansur*'], 420, 0.0, 56, ac), M('“Mansur’un Kalesi”', 510, 0.6, 40),
                     castle_hill_dyn((95, 72, 50), 0.2, 860),
                     chip('1926', ac, 1180, c.get('y', 3.6)),
                     A('*ADIYAMAN*', 1300, c.get('y', 3.6) + 0.2, 110, ac, sfx='ding')]),
        Scene(d[2], [B('Nemrut Dağı', 420, 0.0, 62, ac), nemrut_dyn(),
                     M('2.100 metreyi aşan zirve', 760, 0.6, 36),
                     B(['Kommagene Kralı', '*Antiokhos’un anıt mezarı*'], 1300, c.get('a', 2.0), 50, ac)]),
        Scene(d[3], [B('Yere düşmüş başlar bile…', 420, 0.0, 54), heads_dyn(ac, c.get('m', 1.4)),
                     A(['*2 METREDEN*', 'YÜKSEK!'], 1310, c.get('m', 1.4) + 0.4, 96, ac, sfx='ding')]),
        Scene(d[4], [nemrut_dyn(t_sun=c.get('sun', 3.2)),
                     El(badge_img('UNESCO', '1987', 'DÜNYA MİRASI', ac), 540, 640, 0.2, 'pop', sfx='ding'),
                     B(['Gün doğumu', '*bambaşka güzel*'], 1300, c.get('sun', 3.2) + 0.3, 54, ac)]),
        Scene(d[5], [B('Cendere Köprüsü', 420, 0.0, 60, ac), M('Roma dönemi, yaklaşık 1800 yıllık', 510, 0.5, 38),
                     cendere_dyn(ac, c.get('m2', 3.4)),
                     B(['Tek kemeri tam *34 metre!*'], 1340, c.get('m2', 3.4) + 0.6, 52, ac)]),
        series_cta(d[6], 2, '03', 'AFYONKARAHİSAR', ac, c.get('q', 2.4), c.get('f', 3.4)),
    ]
    return Video(key, 'Adıyaman', ('#140D06', '#3E2914'), ('#FF8C42', '#C2724F', '#FFD27A'), ac, s,
                 {'bpm': 92, 'chords': [[50, 53, 57], [48, 52, 55], [46, 50, 53], [45, 48, 52]]})


def v_afyon(b=AFY_B, c=None, key='il03_afyon'):
    c = c or {}
    ac = '#FF6B81'
    d = durs(b)
    s = [
        Scene(d[0], [chip(SERIES, ac, 400, -0.3), El(plate('03', 'AFYONKARAHİSAR'), 540, 560, -0.25, 'pop', sfx='pop'),
                     A(['BÜYÜK TAARRUZ', '*BURADA*', 'BAŞLADI!'], 930, -0.1, 128, ac),
                     E(FLAG, 1260, 120, c.get('h', 2.4), idle='float', sfx='pop')]),
        Scene(d[1], [B('İsmi üç kelimeden oluşuyor', 420, 0.0, 54), word_tiles_dyn(ac, c.get('mrg', 3.8), c.get('words'))]),
        Scene(d[2], [castle_hill_dyn((28, 26, 32), 0.0, 950),
                     counter(lambda v: f'{int(round(v))} m', 226, 470, c.get('m', 1.6), 1.2, 130, ac, sfx='ding'),
                     B('Volkanik kara kayanın üstündeki kale', 1275, 0.3, 46),
                     B(['Tarihi *Hititlere* kadar uzanıyor'], 1385, c.get('h2', 4.4), 44, ac)]),
        Scene(d[3], [B('Uzun yıllar adı sadece…', 420, 0.0, 54), sign_dyn(ac, c.get('flip', 2.9)),
                     chip('2004 • MECLİS KARARI', ac, 1300, c.get('flip', 2.9))]),
        Scene(d[4], [kocatepe_dyn(0.2), chip('26 AĞUSTOS 1922 • KOCATEPE', ac, 400, 0.0),
                     A(['BÜYÜK', '*TAARRUZ*'], 640, 0.4, 130, ac, sfx='pop'),
                     E(FLAG, 850, 90, 1.0, idle='float', x=470),
                     B(['30 Ağustos’ta', '*zaferle sonuçlandı*'], 1350, c.get('z', 3.8), 56, ac, sfx='ding')]),
        Scene(d[5], [A(['AFYON', '*LEZZETLERİ*'], 470, 0.0, 120, ac), food_dyn()]),
        series_cta(d[6], 3, '04', 'AĞRI', ac, c.get('q', 2.4), c.get('f', 3.4)),
    ]
    return Video(key, 'Afyonkarahisar', ('#0C0A12', '#2B1222'), ('#B0203A', '#6A2C91', '#FF5A5F'), ac, s,
                 {'bpm': 96, 'chords': [[52, 55, 59], [50, 53, 57], [48, 52, 55], [47, 50, 54]]})


VIDEOS3 = {'il01_adana': v_adana, 'il02_adiyaman': v_adiyaman, 'il03_afyon': v_afyon}
