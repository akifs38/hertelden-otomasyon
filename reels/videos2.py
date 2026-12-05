"""Videos 4-6: sky colour, Yalova, AI agenda. Each takes P = {'d': scene durations, 's': second-sentence starts}."""
from videos import *

F = 30


def fr_round(x):
    return round(x * F) / F


def mk(P, i):
    return fr_round(P['d'][i])


def sp(P, i, default):
    v = P.get('s', {}).get(i)
    return default if v is None else v


def under(dyn):
    dyn.under = True
    return dyn


# ------------------------------------------------------------ sky drawings
def clouds_dyn():
    def fn(fr, tl, dur):
        a = clamp((tl + 0.3) / 0.3) * out_alpha(tl, dur)
        d = ImageDraw.Draw(fr, 'RGBA')
        for (cx, cy, s, v) in [(250, 640, 1.0, 22), (800, 560, 0.8, -18), (640, 760, 0.6, 30)]:
            x = cx + v * tl
            for (dx, dy, r) in [(-60, 10, 50), (-10, -20, 66), (50, 0, 54), (95, 18, 40), (-100, 25, 34)]:
                rr = r * s
                d.ellipse((x + dx * s - rr, cy + dy * s - rr, x + dx * s + rr, cy + dy * s + rr), fill=(255, 255, 255, int(235 * a)))
    return Dyn(fn)


RAINBOW = ['#FF3B30', '#FF9500', '#FFD60A', '#34C759', '#2F8CFF', '#3F3BD8', '#9B3BFF']


def prism_dyn(t_fan=0.9):
    top, bl, br = (540, 560), (400, 860), (680, 860)
    hit, ex = (468, 714), (612, 714)

    def fn(fr, tl, dur):
        oa = out_alpha(tl, dur)
        d = ImageDraw.Draw(fr, 'RGBA')
        pa = clamp(tl / 0.3) * oa
        p1 = eo3((tl - 0.3) / 0.6)
        if p1 > 0:
            x = 40 + (hit[0] - 40) * p1
            y = 714
            d.line([(40, y), (x, y)], fill=(255, 255, 255, int(240 * oa)), width=14)
        p2 = eo3((tl - t_fan) / 0.8)
        if p2 > 0:
            d.polygon([hit, ex, (ex[0], ex[1] + 8), (hit[0], hit[1] + 8)], fill=(255, 255, 255, int(150 * oa)))
            for k, c in enumerate(RAINBOW):
                cc = hexc(c)
                L = 420 * p2
                y0 = 640 + k * 52
                y1 = y0 + 52
                fx = ex[0] + L
                fy0 = ex[1] + (y0 - ex[1]) * p2
                fy1 = ex[1] + (y1 - ex[1]) * p2
                d.polygon([(ex[0], ex[1] + k * 1.2), (fx, fy0), (fx, fy1), (ex[0], ex[1] + (k + 1) * 1.2)], fill=(cc[0], cc[1], cc[2], int(235 * oa)))
        d.polygon([top, br, bl], fill=(200, 230, 255, int(70 * pa)), outline=(255, 255, 255, int(230 * pa)))
        d.line([top, br, bl, top], fill=(255, 255, 255, int(230 * pa)), width=5, joint='curve')
    return Dyn(fn)


def scatter_dyn(t_scatter=1.4):
    cx, cy = 540, 740
    rnd = [(math.radians(a), 0.6 + 0.4 * ((a * 37) % 11) / 11) for a in range(0, 360, 26)]

    def wave(d, x0, y0, ang, L, col, a, w=5, amp=10, ph=0.0):
        pts = []
        for k in range(26):
            q = k / 25 * L
            off = amp * math.sin(q * 0.09 + ph)
            pts.append((x0 + math.cos(ang) * q - math.sin(ang) * off, y0 + math.sin(ang) * q + math.cos(ang) * off))
        d.line(pts, fill=(col[0], col[1], col[2], a), width=w, joint='curve')

    def fn(fr, tl, dur):
        oa = out_alpha(tl, dur)
        d = ImageDraw.Draw(fr, 'RGBA')
        a = int(255 * clamp(tl / 0.3) * oa)
        red, blue = hexc('#FF4D4D'), hexc('#4DB2FF')
        p = eo3((tl - 0.2) / 0.9)
        wave(d, 40, cy - 14, 0, (cx - 60) * p, blue, a, amp=9, ph=-tl * 8)
        wave(d, 40, cy + 14, 0, (cx - 60) * p, red, a, amp=6, ph=-tl * 5)
        for (dx, dy) in [(-22, 0), (22, 0)]:
            d.ellipse((cx + dx - 26, cy + dy - 26, cx + dx + 26, cy + dy + 26), fill=(255, 255, 255, a), outline=(160, 200, 255, a), width=3)
        if tl > t_scatter:
            q = tl - t_scatter
            wave(d, cx + 50, cy + 14, 0, min(470, q * 600), red, a, amp=6, ph=-tl * 5)
            for i, (ang, s) in enumerate(rnd):
                L = min(330 * s, q * 420 * s)
                x0, y0 = cx + math.cos(ang) * 55, cy + math.sin(ang) * 55
                wave(d, x0, y0, ang, L, blue, int(a * 0.9), w=4, amp=7, ph=-tl * 8 + i)
    return Dyn(fn)


def spectrum_dyn(y=640):
    def fn(fr, tl, dur):
        oa = out_alpha(tl, dur)
        a = clamp(tl / 0.4) * oa
        if a <= 0:
            return
        x0, x1, h = 110, 970, 90
        im = Image.new('RGBA', (x1 - x0, h))
        arr = np.zeros((h, x1 - x0, 4), np.uint8)
        stops = ['#8B2BFF', '#3F3BD8', '#2F8CFF', '#34C759', '#FFD60A', '#FF9500', '#FF3B30']
        cols = np.array([hexc(c)[:3] for c in stops], float)
        u = np.linspace(0, len(stops) - 1, x1 - x0)
        i0 = np.floor(u).astype(int).clip(0, len(stops) - 2)
        fr_ = (u - i0)[:, None]
        row = cols[i0] * (1 - fr_) + cols[i0 + 1] * fr_
        arr[..., :3] = row[None].astype(np.uint8)
        arr[..., 3] = int(255 * a)
        im = Image.fromarray(arr, 'RGBA')
        m = Image.new('L', im.size, 0)
        ImageDraw.Draw(m).rounded_rectangle((0, 0, im.width - 1, h - 1), radius=26, fill=int(255 * a))
        im.putalpha(m)
        comp(fr, im, x0, y - h // 2)
        d = ImageDraw.Draw(fr, 'RGBA')
        f = font(POPB, 34)
        for t, x in [('mor', 150), ('mavi', 330), ('kırmızı', 900)]:
            tw = f.getlength(t)
            d.text((x - tw / 2, y + 60), t, font=f, fill=(255, 255, 255, int(230 * a)))
        pa = clamp((tl - 1.2) / 0.3) * oa
        if pa > 0:
            bx = 150 + 6 * math.sin(tl * 6)
            d.polygon([(bx - 20, y - 90), (bx + 20, y - 90), (bx, y - 58)], fill=(255, 255, 255, int(255 * pa)))
            t = 'en çok saçılan'
            d.text((bx - 20, y - 140), t, font=font(POPM, 32), fill=(255, 255, 255, int(230 * pa)))
    return Dyn(fn)


def reason(ch, text, y, t0):
    return [El(emoji_img(ch, 96), 170, y, t0, 'pop', sfx='pop'),
            leftalign(El(text_img(text, POPB, 44, maxw=700, align='left', lh=1.18), 0, y, t0 + 0.1, 'left'), 250)]


def sunset_dyn(t_long=2.0, t_glow=4.0):
    cx, R, top = 540, 1700, 1060
    cy = top + R
    atm = 190

    def fn(fr, tl, dur):
        oa = out_alpha(tl, dur)
        a = clamp(tl / 0.3) * oa
        g = clamp((tl - t_glow) / 1.2) * oa
        if g > 0:
            b = blob('#FF7A1A', 1300, 0.75)
            comp(fr, with_alpha(b, g), -520, top - 650)
        d = ImageDraw.Draw(fr, 'RGBA')
        d.ellipse((cx - R - atm, cy - R - atm, cx + R + atm, cy + R + atm), fill=(90, 170, 255, int(70 * a)))
        d.ellipse((cx - R, cy - R, cx + R, cy + R), fill=(28, 70, 60, int(255 * a)))
        d.ellipse((cx - 14, top - 40, cx + 14, top - 12), fill=(255, 255, 255, int(255 * a)))
        d.rounded_rectangle((cx - 10, top - 14, cx + 10, top + 4), radius=6, fill=(255, 255, 255, int(255 * a)))
        draw_sun(fr, cx, 560, 42, tl, a)
        p1 = eo3((tl - 0.4) / 0.6)
        if p1 > 0:
            d.line([(cx, 610), (cx, 610 + (top - 50 - 610) * p1)], fill=(255, 230, 120, int(200 * a)), width=6)
            d.line([(cx + 26, top - 30 - atm + 20), (cx + 26, top - 34)], fill=(255, 255, 255, int(220 * a * p1)), width=4)
            d.text((cx + 40, top - atm - 4), 'kısa yol', font=font(POPB, 32), fill=(255, 255, 255, int(220 * a * p1)))
        p2 = eo3((tl - t_long) / 1.0)
        if p2 > 0:
            draw_sun(fr, 60, top - 30, 36, tl, a * clamp((tl - t_long) / 0.3))
            x = 100 + (cx - 30 - 100) * p2
            d.line([(100, top - 30), (x, top - 30)], fill=(255, 150, 60, int(240 * a)), width=8)
            d.text((130, top - 90), 'çok uzun yol', font=font(POPB, 32), fill=(255, 210, 160, int(230 * a * p2)))
    return Dyn(fn)


def mars_dyn():
    def fn(fr, tl, dur):
        oa = out_alpha(tl, dur)
        a = clamp(tl / 0.35) * oa
        if a <= 0:
            return
        sky = grad_v(W, H, '#B9774A', '#E7B57F')
        comp(fr, with_alpha(sky, a), 0, 0)
        sy = 1090 + 40 * clamp(tl / dur)
        b = blob('#8EC5FF', 520, 0.95)
        comp(fr, with_alpha(b, a), 700 - 260, sy - 260)
        d = ImageDraw.Draw(fr, 'RGBA')
        d.ellipse((700 - 20, sy - 20, 700 + 20, sy + 20), fill=(240, 248, 255, int(255 * a)))
        pts = [(0, 1150)]
        for k in range(0, 1081, 40):
            pts.append((k, 1150 - 40 * math.sin(k * 0.006) - 22 * math.sin(k * 0.019 + 1)))
        pts += [(W, H), (0, H)]
        d.polygon(pts, fill=(92, 44, 30, int(255 * a)))
        pts2 = [(0, 1260)] + [(k, 1260 - 30 * math.sin(k * 0.009 + 2)) for k in range(0, 1081, 40)] + [(W, H), (0, H)]
        d.polygon(pts2, fill=(64, 30, 22, int(255 * a)))
    return under(Dyn(fn))


@functools.lru_cache(None)
def grad_v(w, h, c1, c2):
    y = np.linspace(0, 1, h)[:, None, None]
    a, b = np.array(hexc(c1)[:3], float), np.array(hexc(c2)[:3], float)
    arr = (a * (1 - y) + b * y).repeat(w, 1).astype(np.uint8)
    return Image.fromarray(arr, 'RGB').convert('RGBA')


# ------------------------------------------------------------ Yalova drawings
def plate_img():
    w, h = 620, 150
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, w - 1, h - 1), radius=18, fill=(250, 250, 250, 255), outline=(20, 20, 20, 255), width=6)
    d.rounded_rectangle((6, 6, 86, h - 7), radius=12, fill=(20, 60, 170, 255))
    f = font(POPB, 34)
    d.text((46 - f.getlength('TR') / 2, h - 58), 'TR', font=f, fill=(255, 255, 255, 255))
    fa = font(ANTON, 104)
    t = '77 YALOVA'
    d.text((110 + (w - 120 - fa.getlength(t)) / 2, 2), t, font=fa, fill=(20, 20, 20, 255))
    return add_shadow(im, blur=14, off=8, op=0.5)


def area_dyn(accent, t0=0.4):
    x0, y0, S = 250, 500, 580
    n = S / math.sqrt(40838 / 798)
    col = hexc(accent)

    def fn(fr, tl, dur):
        oa = out_alpha(tl, dur)
        a = clamp(tl / 0.3) * oa
        d = ImageDraw.Draw(fr, 'RGBA')
        d.rectangle((x0, y0, x0 + S, y0 + S), fill=(255, 255, 255, int(40 * a)), outline=(255, 255, 255, int(230 * a)), width=5)
        k = 0
        for r in range(7):
            for c in range(7):
                u = tl - t0 - k * 0.035
                k += 1
                if u <= 0:
                    continue
                s = eback(u / 0.25)
                aa = clamp(u / 0.1) * oa
                cx, cy = x0 + c * n + n / 2, y0 + r * n + n / 2
                hs = (n / 2 - 3) * s
                d.rectangle((cx - hs, cy - hs, cx + hs, cy + hs), fill=(col[0], col[1], col[2], int(230 * aa)))
        u = tl - t0 - 49 * 0.035
        if u > 0:
            aa = int(150 * clamp(u / 0.3) * oa)
            d.rectangle((x0 + 7 * n + 2, y0 + 2, x0 + S - 2, y0 + S - 2), fill=(col[0], col[1], col[2], aa))
            d.rectangle((x0 + 2, y0 + 7 * n + 2, x0 + 7 * n, y0 + S - 2), fill=(col[0], col[1], col[2], aa))
        f = font(POPB, 40)
        d.text((x0 + 16, y0 - 58), 'KONYA', font=f, fill=(255, 255, 255, int(255 * a)))
        tw = font(POPM, 30).getlength('1 kare = 1 Yalova')
        d.text((x0 + S - tw, y0 - 50), '1 kare = 1 Yalova', font=font(POPM, 30), fill=(255, 255, 255, int(210 * a)))
    return Dyn(fn)


def house(d, x, base, a, w=330):
    h = 230
    d.rectangle((x, base - h, x + w, base), fill=(238, 226, 200, a), outline=(120, 90, 60, a), width=4)
    for k in range(1, 8):
        yy = base - h + k * h / 8
        d.line([(x + 4, yy), (x + w - 4, yy)], fill=(200, 180, 150, a), width=2)
    d.polygon([(x - 24, base - h), (x + w + 24, base - h), (x + w / 2, base - h - 130)], fill=(150, 60, 45, a))
    for wx in (x + 40, x + w - 110):
        d.rectangle((wx, base - h + 50, wx + 70, base - h + 130), fill=(90, 150, 200, a), outline=(255, 255, 255, a), width=5)
    d.rectangle((x + w / 2 - 35, base - 110, x + w / 2 + 35, base), fill=(110, 70, 40, a))


def tree(d, x, base, a, t, reach=250):
    d.polygon([(x - 34, base), (x + 34, base), (x + 22, base - 330), (x - 22, base - 330)], fill=(110, 75, 45, a))
    d.line([(x, base - 300), (x + reach * 0.6, base - 380), (x + reach, base - 360)], fill=(110, 75, 45, a), width=16, joint='curve')
    sway = 4 * math.sin(t * 1.6)
    for (dx, dy, r) in [(0, -470, 150), (-110, -400, 110), (110, -410, 115), (-40, -560, 105), (70, -540, 100), (reach - 30, -390, 70), (reach - 90, -410, 75)]:
        d.ellipse((x + dx - r + sway, base + dy - r, x + dx + r + sway, base + dy + r), fill=(46, 140, 70, a))
    for (dx, dy, r) in [(-30, -500, 60), (60, -470, 55), (reach - 40, -405, 35)]:
        d.ellipse((x + dx - r + sway, base + dy - r, x + dx + r + sway, base + dy + r), fill=(70, 170, 90, a))


def kosk_dyn(slide_t0=None, slide_dur=2.2, shift=190, rails=False, accent='#FF6B5B'):
    base = 1080
    tx, hx = 210, 470

    def fn(fr, tl, dur):
        oa = out_alpha(tl, dur)
        a = int(255 * clamp(tl / 0.3) * oa)
        d = ImageDraw.Draw(fr, 'RGBA')
        d.rectangle((0, base, W, base + 18), fill=(60, 110, 60, a))
        if rails:
            for xx in range(hx - 30, 1080, 34):
                d.rectangle((xx, base - 6, xx + 14, base + 14), fill=(90, 70, 50, a))
            d.line([(hx - 40, base - 2), (1080, base - 2)], fill=(190, 190, 200, a), width=6)
            d.line([(hx - 40, base + 10), (1080, base + 10)], fill=(150, 150, 160, a), width=4)
        p = 0
        if slide_t0 is not None:
            p = eo3((tl - slide_t0) / slide_dur) if tl > slide_t0 else 0
        house(d, hx + shift * p, base - (8 if rails else 0), a)
        tree(d, tx, base, a, tl, reach=330)
        if slide_t0 is not None and tl > slide_t0:
            ya = base + 70
            x1 = hx + shift * p
            col = hexc(accent)
            d.line([(hx, ya), (x1, ya)], fill=(col[0], col[1], col[2], a), width=6)
            d.line([(hx, ya - 18), (hx, ya + 18)], fill=(255, 255, 255, a), width=4)
            d.line([(x1, ya - 18), (x1, ya + 18)], fill=(255, 255, 255, a), width=4)
            t = f'{4.8 * p:.2f} m'.replace('.', ',')
            f = font(ANTON, 72)
            d.text(((hx + x1) / 2 - f.getlength(t) / 2, ya + 20), t, font=f, fill=(col[0], col[1], col[2], a))
    return Dyn(fn)


# ------------------------------------------------------------ AI drawings
def bars_dyn(accent, t_lab=2.0):
    base, top = 1150, 560

    def fn(fr, tl, dur):
        oa = out_alpha(tl, dur)
        a = clamp(tl / 0.3) * oa
        d = ImageDraw.Draw(fr, 'RGBA')
        d.line([(170, base), (910, base)], fill=(255, 255, 255, int(200 * a)), width=4)
        col = hexc(accent)
        for i, (lab, h, c, t0) in enumerate([('2025', 260, (180, 180, 200), 0.3), ('2026', 560, col[:3], 1.0)]):
            g = eo3((tl - t0) / 0.9)
            if g <= 0:
                continue
            x = 330 + i * 420
            hh = h * g
            d.rounded_rectangle((x - 110, base - hh, x + 110, base), radius=18, fill=(c[0], c[1], c[2], int(235 * a)))
            f = font(POPB, 44)
            d.text((x - f.getlength(lab) / 2, base + 18), lab, font=f, fill=(255, 255, 255, int(230 * a)))
        if tl > t_lab:
            t = '2 KATINDAN FAZLA'
            f = font(ANTON, 64)
            aa = int(255 * clamp((tl - t_lab) / 0.3) * oa)
            d.text((750 - f.getlength(t) / 2, base - 640), t, font=f, fill=(col[0], col[1], col[2], aa))
    return Dyn(fn)


def dots_dyn(accent, t0=0.3, lit_t=1.6):
    cols, rows, sp_ = 40, 25, 22
    x0 = 540 - (cols - 1) * sp_ / 2
    y0 = 590
    lit = {(7, 5), (22, 11), (31, 3), (13, 19)}
    col = hexc(accent)

    def fn(fr, tl, dur):
        oa = out_alpha(tl, dur)
        d = ImageDraw.Draw(fr, 'RGBA')
        for r in range(rows):
            u = tl - t0 - r * 0.03
            if u <= 0:
                continue
            a = int(90 * clamp(u / 0.15) * oa)
            yy = y0 + r * sp_
            for c in range(cols):
                if (c, r) in lit and tl > lit_t:
                    continue
                xx = x0 + c * sp_
                d.ellipse((xx - 5, yy - 5, xx + 5, yy + 5), fill=(255, 255, 255, a))
        if tl > lit_t:
            q = tl - lit_t
            for (c, r) in lit:
                xx, yy = x0 + c * sp_, y0 + r * sp_
                rr = 10 * eback(q / 0.3) + 2 * math.sin(tl * 6)
                d.ellipse((xx - rr * 2.2, yy - rr * 2.2, xx + rr * 2.2, yy + rr * 2.2), fill=(col[0], col[1], col[2], int(60 * oa)))
                d.ellipse((xx - rr, yy - rr, xx + rr, yy + rr), fill=(col[0], col[1], col[2], int(255 * oa)))
    return Dyn(fn)


def ring_dyn(color, pct=42, cx=540, cy=760, R=230, w=48, t0=0.3):
    col = hexc(color)
    cache = {}

    def fn(fr, tl, dur):
        oa = out_alpha(tl, dur)
        a = clamp(tl / 0.3) * oa
        d = ImageDraw.Draw(fr, 'RGBA')
        d.ellipse((cx - R, cy - R, cx + R, cy + R), outline=(255, 255, 255, int(50 * a)), width=w)
        p = eo3((tl - t0) / 1.4)
        if p > 0:
            d.arc((cx - R, cy - R, cx + R, cy + R), -90, -90 + 360 * pct / 100 * p, fill=(col[0], col[1], col[2], int(255 * a)), width=w)
        t = f'%{int(round(pct * p))}'
        if t not in cache:
            cache[t] = text_img(t, ANTON, 130, color=color)
        im = cache[t]
        comp(fr, with_alpha(im, a), cx - im.width / 2, cy - im.height / 2)
    return Dyn(fn)


# ------------------------------------------------------------ the videos
SKY_P = {'d': [3.6, 4.6, 8.6, 8.5, 8.5, 6.9, 4.6], 's': {2: 5.1, 3: 4.1, 4: 4.9, 5: 4.3}}
YAL_P = {'d': [3.8, 6.5, 5.0, 3.8, 8.0, 8.0, 5.6], 's': {1: 3.0, 4: 5.2, 5: 4.7}}
AI_P = {'d': [4.3, 7.4, 7.8, 6.3, 8.8, 5.2, 5.0], 's': {2: 2.2, 4: 2.0}}


def v_sky(P=SKY_P, key='gokyuzu'):
    ac = '#FFC94D'
    blue = '#8FD3FF'
    s = [
        Scene(mk(P, 0), [chip('FİZİK • ÇOCUKLAR İÇİN DE', ac, 400, -0.3), clouds_dyn(),
                         A(['GÖKYÜZÜ', 'NEDEN *MAVİ?*'], 1040, -0.2, 160, blue, sfx='pop'),
                         M('Cevap sandığından çok daha ilginç', 1300, 0.8, 40)]),
        Scene(mk(P, 1), [B('Güneş ışığı beyaz görünür ama…', 420, 0.0, 52), prism_dyn(),
                         B(['içinde gökkuşağının', '*bütün renkleri* vardır'], 1110, 1.2, 58, ac)]),
        Scene(mk(P, 2), [B('Havadaki moleküller ışığı saçar', 420, 0.0, 52), scatter_dyn(1.4),
                         A(['MAVİ, KIRMIZIDAN', '*5 KATTAN FAZLA*', 'SAÇILIR'], 1150, 2.6, 92, ac, sfx='ding'),
                         M(['Bu yüzden mavi ışık gökyüzünün', 'her yerinden gözümüze gelir'], 1390, sp(P, 2, 5.1), 36)]),
        Scene(mk(P, 3), [B(['Peki neden *mor* değil?'], 420, 0.0, 62, '#C28BFF'), spectrum_dyn(650)]
              + reason('☀', ['Güneş daha az', 'mor ışık yayar'], 930, sp(P, 3, 4.1))
              + reason('\U0001F441', ['Gözümüz mora', 'daha az duyarlıdır'], 1150, sp(P, 3, 4.1) + 1.6)),
        Scene(mk(P, 4), [B('Gün batımında ışığın yolu', 400, 0.0, 52), sunset_dyn(1.6, sp(P, 4, 4.9)),
                         A(['NEREDEYSE *40 KAT*', 'DAHA UZUN!'], 1210, 2.4, 96, ac, sfx='ding'),
                         B(['Mavi yolda saçılır,', 'bize *turuncu ve kırmızı* kalır'], 1390, sp(P, 4, 4.9), 44, '#FF9A3C')]),
        Scene(mk(P, 5), [mars_dyn(), A(["MARS'TA", '*TAM TERSİ!*'], 520, 0.1, 140, '#9BD7FF', sfx='pop'),
                         B(['Gündüz gökyüzü turuncu,', 'gün batımı *mavi!*'], 800, 1.0, 56, '#9BD7FF'),
                         M(['Temsilî çizim. Gerçeğini NASA’nın', 'Curiosity aracı 2015’te görüntüledi'], 1400, sp(P, 5, 4.3), 34)]),
        cta(ac, ['Bunu bilmeyen bir', 'arkadaşına gönder!'], '\U0001F4E9', 'PAYLAŞ'),
    ]
    s[6].dur = mk(P, 6)
    return Video(key, 'Gökyüzü', ('#061A3A', '#0E4C8C'), ('#2FA8FF', '#7FD1FF', '#1B6BFF'), ac, s,
                 {'bpm': 96, 'chords': [[52, 55, 59], [48, 52, 55], [55, 59, 62], [50, 54, 57]]})


def v_yalova(P=YAL_P, key='yalova'):
    ac = '#FF6B5B'
    s = [
        Scene(mk(P, 0), [chip('TÜRKİYE • İLLER', ac, 400, -0.3), E(FLAG, 590, 160, -0.25, idle='float'),
                         A(["TÜRKİYE'NİN", 'EN KÜÇÜK İLİ', 'HANGİSİ?'], 920, -0.2, 130, ac, sfx='pop'),
                         A('*YALOVA!*', 1260, 2.0, 140, '#FFD23F', sfx='ding')]),
        Scene(mk(P, 1), [El(plate_img(), 540, 520, 0.0, 'pop', sfx='pop'),
                         counter(lambda v: f'{int(round(v))} km²', 798, 790, 0.4, 1.3, 200, ac),
                         M('Türkiye’nin yüzölçümü en küçük ili', 960, 0.9, 40),
                         B(['*1995*’te İstanbul’dan', 'ayrılarak il oldu'], 1170, sp(P, 1, 3.0), 58, ac)]),
        Scene(mk(P, 2), [B('Konya’nın içine…', 392, 0.0, 50), area_dyn(ac, 0.4),
                         A(["*50'DEN FAZLA*", 'YALOVA SIĞAR!'], 1240, 1.9, 96, ac, sfx='ding'),
                         M('Alanlar ölçekli kare olarak gösterildi', 1410, 2.4, 30, alpha=180)]),
        Scene(mk(P, 3), [B('Ama küçük ilin büyük bir hikâyesi var:', 470, 0.0, 46),
                         E('\U0001F3E1', 720, 190, 0.4, idle='float', x=380, sfx='pop'),
                         E('\U0001F333', 700, 220, 0.5, idle='float', x=700),
                         A(['*YÜRÜYEN*', 'KÖŞK'], 1060, 0.9, 170, ac, sfx='ding')]),
        Scene(mk(P, 4), [chip('1930 • YALOVA', ac, 400, 0.0), kosk_dyn(),
                         M(['Köşkün yanındaki ulu çınarın', 'dalı binaya zarar veriyordu'], 1200, 0.6, 40),
                         B(['Atatürk’ün kararı:', '*Dal kesilmeyecek, köşk kaydırılacak!*'], 1360, sp(P, 4, 5.2), 46, ac)]),
        Scene(mk(P, 5), [B('Köşk raylarla kaydırıldı', 400, 0.0, 54), kosk_dyn(0.6, 2.6, rails=True, accent=ac),
                         B(['Hem köşk hem de', '*400 yıllık çınar* kurtuldu'], 1340, sp(P, 5, 4.7), 50, '#7CE08A')]),
        cta(ac, ['Senin ilinin ilginç bir', 'hikâyesi var mı?'], '\U0001F447', 'YORUMA YAZ'),
    ]
    s[6].dur = mk(P, 6)
    return Video(key, 'Yalova', ('#03201F', '#0A4744'), ('#18C3A8', '#E30A17', '#2E8BFF'), ac, s,
                 {'bpm': 98, 'chords': [[55, 59, 62], [52, 55, 59], [48, 52, 55], [50, 54, 57]]})


def v_ai(P=AI_P, key='yapayzeka'):
    ac = '#B8FF3D'
    red = '#FF4D6D'
    s = [
        Scene(mk(P, 0), [chip('YAPAY ZEKÂ GÜNDEMİ', ac, 400, -0.3),
                         E('\U0001F916', 600, 170, -0.25, idle='float', x=420), E('\U0001F6D2', 600, 170, -0.15, idle='float', x=660),
                         A(['YAPAY ZEKÂYA', 'ALIŞVERİŞ', 'YAPTIRDILAR'], 950, -0.2, 130, ac, sfx='pop'),
                         B('Sonuç şaşırttı!', 1270, 1.6, 60, sfx='pop')]),
        Scene(mk(P, 1), [B(['Yapay zekâdan alışveriş', 'sitelerine gelen ziyaretler'], 420, 0.0, 50), bars_dyn(ac),
                         M('ABD, Şükran Günü • Adobe verileri', 1330, 1.2, 34)]),
        Scene(mk(P, 2), [A(['SADECE *BİNDE 4*'], 450, sp(P, 2, 2.2), 120, ac, sfx='ding'), dots_dyn(ac, 0.2, sp(P, 2, 2.2) + 0.6),
                         B(['Black Friday’de e-ticaret işlemlerinin', 'sadece binde 4’ünü yapay zekâ yaptı'], 1230, sp(P, 2, 2.2) + 1.2, 42),
                         M('Kaynak: Bain & Company', 1370, sp(P, 2, 2.2) + 1.8, 30, alpha=180)]),
        Scene(mk(P, 3), [B('Visa’nın testi', 420, 0.0, 58), ring_dyn(red, 42),
                         B(['asistanlar denemelerin', '%42’sinde *başarısız* oldu'], 1100, 1.0, 52, red),
                         M(['22 alışveriş asistanı test edildi;', 'bazıları yanlış ürünü seçti'], 1290, 2.2, 36)]),
        Scene(mk(P, 4), [B('Türkiye’den haber:', 410, 0.0, 54), E(FLAG, 540, 110, 0.1),
                         counter(lambda v: f'{int(round(v / 1000)) * 1000:,}'.replace(',', '.'), 100000, 700, sp(P, 4, 2.0), 1.2, 170, ac),
                         B('yapay zekâ uygulama profesyoneli', 860, sp(P, 4, 2.0) + 0.4, 46),
                         A('+10.000', 1010, sp(P, 4, 2.0) + 2.6, 110, sfx='pop'),
                         B('ileri düzey uzman', 1130, sp(P, 4, 2.0) + 2.8, 46),
                         chip('2 YIL İÇİNDE', ac, 1240, sp(P, 4, 2.0) + 3.4),
                         M('Sanayi ve Teknoloji Bakanı Mehmet Fatih Kacır, 4 Aralık', 1350, sp(P, 4, 2.0) + 3.8, 30, alpha=180)]),
        Scene(mk(P, 5), [counter(lambda v: f'{v / 1e6:.0f} MİLYON' if v > 999999 else f'{v / 1e6:.1f} MİLYON'.replace('.', ','), 5e6, 560, 0.2, 1.2, 170, ac),
                         B(['vatandaşa yapay zekâ', '*okuryazarlığı* hedefi'], 770, 0.6, 54, ac),
                         people(ac, n=24, top=990, t0=1.0)]),
        cta(ac, ['Sen alışverişini bir', 'yapay zekâya emanet', 'eder miydin?'], '\U0001F914', 'YORUMA YAZ'),
    ]
    s[6].dur = mk(P, 6)
    return Video(key, 'Yapay zekâ', ('#09091C', '#1A1340'), ('#7A5CFF', '#22D3EE', '#FF3D9A'), ac, s,
                 {'bpm': 102, 'chords': [[57, 60, 64], [53, 57, 60], [55, 59, 62], [52, 55, 59]]})


VIDEOS2 = {'gokyuzu': v_sky, 'yalova': v_yalova, 'yapayzeka': v_ai}
