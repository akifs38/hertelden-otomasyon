"""Plaka Plaka Türkiye: 07 Antalya, 08 Artvin, 09 Aydın çizimleri."""
from videos4 import *


def _g(tl, dur, t0=0.0, fade=0.3):
    return clamp((tl - t0) / fade) * out_alpha(tl, dur)


def _bez(p0, p1, p2, n=16):
    """İkinci derece Bezier eğrisi noktaları."""
    out = []
    for k in range(n + 1):
        t = k / n
        x = (1 - t) ** 2 * p0[0] + 2 * (1 - t) * t * p1[0] + t ** 2 * p2[0]
        y = (1 - t) ** 2 * p0[1] + 2 * (1 - t) * t * p1[1] + t ** 2 * p2[1]
        out.append((x, y))
    return out


# ------------------------------------------------------------ Antalya
def santa_hat_dyn(cx=540, cy=1150, s=1.0, t0=0.0):
    """Sembolik Noel şapkası (kişi çizilmez)."""
    def fn(fr, tl, dur):
        u = tl - t0
        if u <= 0:
            return
        a = clamp(u / 0.25) * out_alpha(tl, dur)
        A_ = int(255 * a)
        k = s * (0.75 + 0.25 * eback(min(1.0, u / 0.45)))
        bob = 8 * math.sin(tl * 2.2)
        sway = 18 * math.sin(tl * 1.7)
        d = ImageDraw.Draw(fr, 'RGBA')
        X = lambda x: cx + x * k
        Y = lambda y: cy + bob + y * k
        tip = (X(300) + sway, Y(-230))
        outer = _bez((X(-210), Y(-40)), (X(-150), Y(-430)), (X(130), Y(-410)))
        outer += _bez((X(130), Y(-410)), (X(300), Y(-390)), tip)[1:]
        inner = _bez(tip, (X(210), Y(-330)), (X(120), Y(-300)))
        inner += _bez((X(120), Y(-300)), (X(160), Y(-150)), (X(210), Y(-40)))[1:]
        d.polygon(outer + inner, fill=(214, 36, 48, A_))
        shade = _bez((X(120), Y(-300)), (X(160), Y(-150)), (X(210), Y(-40)))
        d.polygon(shade + [(X(60), Y(-40)), (X(40), Y(-200))], fill=(170, 22, 36, A_))
        d.rounded_rectangle((X(-250), Y(-70), X(250), Y(40)), radius=int(55 * k), fill=(246, 246, 250, A_))
        for j in range(9):
            bx = X(-220 + j * 55)
            d.ellipse((bx - 30 * k, Y(-80), bx + 30 * k, Y(-20)), fill=(255, 255, 255, A_))
        r = 58 * k
        d.ellipse((tip[0] - r, tip[1] - r, tip[0] + r, tip[1] + r), fill=(255, 255, 255, A_))
        d.ellipse((tip[0] - r * 0.5, tip[1] - r * 0.6, tip[0] + r * 0.1, tip[1] - r * 0.1), fill=(232, 236, 245, A_))
    return Dyn(fn)


def church_dyn(accent, cy=1080, t0=0.0):
    """Demre'deki Bizans kilisesini andıran sembolik yapı."""
    col = hexc(accent)

    def fn(fr, tl, dur):
        a = _g(tl, dur, t0)
        if a <= 0:
            return
        A_ = int(255 * a)
        d = ImageDraw.Draw(fr, 'RGBA')
        stone, dark, roof = (222, 196, 160, A_), (186, 158, 122, A_), (168, 92, 64, A_)
        d.rectangle((120, cy, 960, cy + 26), fill=(120, 96, 70, A_))
        d.rectangle((180, cy - 250, 900, cy), fill=stone)
        d.polygon([(160, cy - 250), (920, cy - 250), (860, cy - 300), (220, cy - 300)], fill=roof)
        d.rectangle((420, cy - 380, 660, cy - 290), fill=dark)
        d.pieslice((410, cy - 500, 670, cy - 270), 180, 360, fill=roof)
        d.line([(540, cy - 500), (540, cy - 560)], fill=(240, 220, 170, A_), width=10)
        d.line([(515, cy - 538), (565, cy - 538)], fill=(240, 220, 170, A_), width=10)
        for wx in (450, 515, 580):
            d.rectangle((wx, cy - 360, wx + 30, cy - 310), fill=(70, 50, 40, A_))
        for wx in (240, 340, 680, 780):
            d.rectangle((wx, cy - 190, wx + 56, cy - 90), fill=(80, 58, 44, A_))
            d.pieslice((wx, cy - 218, wx + 56, cy - 162), 180, 360, fill=(80, 58, 44, A_))
        d.rectangle((490, cy - 170, 590, cy), fill=(70, 50, 38, A_))
        d.pieslice((490, cy - 220, 590, cy - 120), 180, 360, fill=(70, 50, 38, A_))
        d.arc((480, cy - 230, 600, cy - 110), 180, 360, fill=(col[0], col[1], col[2], A_), width=6)
    return Dyn(fn)


def name_chain_dyn(accent, t_list, y0=960, gap=170):
    """ATTALEIA -> ADALİA -> ANTALYA: adın yüzyıllar içindeki değişimi."""
    col = hexc(accent)
    words = [('ATTALEIA', 96, (255, 255, 255)), ('ADALİA', 80, (225, 225, 235)), ('ANTALYA', 116, col[:3])]
    kutu = [font(ANTON, sz).getbbox(w) for w, sz, _ in words]

    def fn(fr, tl, dur):
        oa = out_alpha(tl, dur)
        d = ImageDraw.Draw(fr, 'RGBA')
        for i, ((w, sz, c), t0) in enumerate(zip(words, t_list)):
            u = tl - t0
            if u <= 0:
                continue
            a = clamp(u / 0.25) * oa
            s = 0.75 + 0.25 * eback(min(1.0, u / 0.4))
            f = font(ANTON, int(sz * s))
            l, t, r, b = f.getbbox(w)
            y = y0 + i * gap
            atext(fr, (540 - f.getlength(w) / 2, y - (t + b) / 2), w, f, (c[0], c[1], c[2], int(255 * a)))
            if i > 0:
                ust = y - gap + (kutu[i - 1][3] - kutu[i - 1][1]) / 2
                alt = y - (kutu[i][3] - kutu[i][1]) / 2
                ya = (ust + alt) / 2
                aa = int(200 * a)
                d.line([(540, ya - 22), (540, ya + 6)], fill=(255, 255, 255, aa), width=6)
                d.polygon([(522, ya + 2), (558, ya + 2), (540, ya + 22)], fill=(255, 255, 255, aa))
    return Dyn(fn)


def flames_dyn(cy=1200, t0=0.0):
    """Yanartaş: kayalık yamaçta sönmeyen alevler."""
    rng = random.Random(11)
    slope = [(0, cy), (0, cy - 180), (200, cy - 250), (420, cy - 330), (640, cy - 380), (860, cy - 450), (1080, cy - 500), (1080, cy)]

    def sy(x):
        for (x0, y0), (x1, y1) in zip(slope[1:-1], slope[2:-1]):
            if x0 <= x <= x1:
                return y0 + (y1 - y0) * (x - x0) / max(1, x1 - x0)
        return cy - 300
    fires = [(x, sy(x) + 12, h, rng.uniform(0, 6.28)) for x, h in
             [(150, 150), (330, 210), (520, 250), (700, 190), (880, 160), (440, 120), (790, 110)]]
    rocks = [(rng.uniform(40, 1040), rng.uniform(0, 1)) for _ in range(22)]

    def flame(d, x, y, h, w, col, ph, tl):
        sway = 0.18 * h * math.sin(tl * 6 + ph)
        pts = [(x - w, y)]
        pts += _bez((x - w, y), (x - w * 1.1, y - h * 0.55), (x + sway, y - h), 10)[1:]
        pts += _bez((x + sway, y - h), (x + w * 1.1, y - h * 0.55), (x + w, y), 10)[1:]
        d.polygon(pts, fill=col)

    def fn(fr, tl, dur):
        a = _g(tl, dur, t0)
        if a <= 0:
            return
        A_ = int(255 * a)
        d = ImageDraw.Draw(fr, 'RGBA')
        d.polygon(slope, fill=(86, 74, 66, A_))
        for (rx, f) in rocks:
            ry = sy(rx) + 30 + f * (cy - sy(rx) - 60)
            d.ellipse((rx - 26, ry - 12, rx + 26, ry + 12), fill=(66, 56, 50, A_))
        for (x, y, h, ph) in fires:
            fl = 0.82 + 0.12 * math.sin(tl * 13 + ph) + 0.08 * math.sin(tl * 23 + ph * 2)
            hh = h * fl
            for r in range(3, 0, -1):
                d.ellipse((x - 60 * r, y - hh * 0.5 - 40 * r, x + 60 * r, y + 20), fill=(255, 120, 30, int(A_ * 0.06)))
            flame(d, x, y, hh, h * 0.32, (255, 96, 24, A_), ph, tl)
            flame(d, x, y, hh * 0.68, h * 0.22, (255, 178, 46, A_), ph + 0.6, tl)
            flame(d, x, y, hh * 0.36, h * 0.12, (255, 246, 196, A_), ph + 1.2, tl)
            d.ellipse((x - h * 0.36, y - 8, x + h * 0.36, y + 14), fill=(50, 40, 36, A_))
    return Dyn(fn)


def waterfall_dyn(accent, t_measure=None, top=560, sea=1080, t0=0.0):
    """Düden: falezden doğrudan denize dökülen şelale."""
    col = hexc(accent)
    x0, x1 = 410, 610

    def fn(fr, tl, dur):
        a = _g(tl, dur, t0)
        if a <= 0:
            return
        A_ = int(255 * a)
        d = ImageDraw.Draw(fr, 'RGBA')
        d.rectangle((0, sea, W, sea + 150), fill=(28, 120, 170, A_))
        for k in range(9):
            xx = (k * 150 + tl * 50) % (W + 200) - 100
            yy = sea + 30 + (k % 3) * 38
            d.line([(xx, yy), (xx + 70, yy)], fill=(190, 230, 250, int(A_ * 0.6)), width=4)
        d.polygon([(0, top + 30), (300, top), (x0, top + 10), (x0 - 20, sea), (0, sea)], fill=(150, 110, 78, A_))
        d.polygon([(x1, top + 10), (760, top - 10), (1080, top + 20), (1080, sea), (x1 + 30, sea)], fill=(140, 102, 72, A_))
        for (px, py) in [(80, 700), (200, 850), (120, 960), (820, 720), (950, 880), (720, 980), (300, 740)]:
            d.line([(px, py), (px + 60, py + 14)], fill=(110, 80, 56, A_), width=5)
        d.polygon([(0, top + 30), (300, top), (x0, top + 10), (x0, top + 40), (300, top + 34), (0, top + 64)], fill=(84, 150, 70, A_))
        d.polygon([(x1, top + 10), (760, top - 10), (1080, top + 20), (1080, top + 54), (760, top + 26), (x1, top + 42)], fill=(84, 150, 70, A_))
        d.rectangle((x0 - 8, top + 6, x1 + 8, sea), fill=(200, 232, 248, A_))
        for k in range(14):
            xx = x0 + 6 + k * (x1 - x0 - 12) / 13
            ph = (tl * 520 + k * 97) % (sea - top)
            for j in range(3):
                yy = top + (ph + j * (sea - top) / 3) % (sea - top)
                d.line([(xx, yy), (xx, min(sea, yy + 60))], fill=(255, 255, 255, int(A_ * 0.85)), width=5)
        for k in range(7):
            r = 40 + 18 * math.sin(tl * 4 + k)
            mx = x0 - 40 + k * 50
            d.ellipse((mx - r, sea - r * 0.6, mx + r, sea + r * 0.6), fill=(255, 255, 255, int(A_ * 0.55)))
        if t_measure is not None and tl > t_measure:
            p = eo3((tl - t_measure) / 0.8)
            am = int(255 * clamp((tl - t_measure) / 0.3) * out_alpha(tl, dur))
            mx = x1 + 70
            yy = sea - (sea - top) * p
            c = (col[0], col[1], col[2], am)
            d.line([(mx, sea), (mx, yy)], fill=c, width=7)
            d.line([(mx - 16, yy), (mx + 16, yy)], fill=c, width=7)
            d.line([(mx - 16, sea), (mx + 16, sea)], fill=c, width=7)
    return Dyn(fn)


# ------------------------------------------------------------ Artvin
def _house(d, x, base, w, A_, roof=(176, 70, 52)):
    h = w * 0.8
    d.rectangle((x, base - h, x + w, base), fill=(238, 226, 204, A_), outline=(110, 74, 50, A_), width=3)
    d.polygon([(x - w * 0.12, base - h), (x + w * 1.12, base - h), (x + w / 2, base - h - w * 0.5)], fill=(roof[0], roof[1], roof[2], A_))
    d.rectangle((x + w * 0.2, base - h * 0.7, x + w * 0.42, base - h * 0.4), fill=(90, 150, 200, A_))
    d.rectangle((x + w * 0.58, base - h * 0.55, x + w * 0.8, base), fill=(100, 70, 46, A_))


def valley_town_dyn(t_rise=0.0, rise_dur=3.0, cy=1270, t0=0.0, level0=0.0, level1=1.0):
    """Vadi tabanındaki eski ilçe baraj gölünün altında kalır; yeni evler yamaçta."""
    old = [(232, 96), (352, 104), (478, 96), (598, 104), (722, 96)]
    new = [(70, 52), (150, 48), (880, 50), (960, 54)]

    def fn(fr, tl, dur):
        a = _g(tl, dur, t0)
        if a <= 0:
            return
        A_ = int(255 * a)
        d = ImageDraw.Draw(fr, 'RGBA')
        d.polygon([(0, cy - 620), (180, cy - 520), (380, cy - 260), (220, cy), (0, cy)], fill=(62, 104, 72, A_))
        d.polygon([(1080, cy - 640), (900, cy - 540), (700, cy - 260), (860, cy), (1080, cy)], fill=(54, 94, 66, A_))
        d.polygon([(0, cy - 620), (90, cy - 700), (180, cy - 520)], fill=(90, 130, 96, A_))
        d.polygon([(1080, cy - 640), (990, cy - 720), (900, cy - 540)], fill=(80, 120, 88, A_))
        d.rectangle((200, cy - 40, 880, cy), fill=(120, 100, 76, A_))
        for x, w in old:
            _house(d, x, cy - 40, w, A_)
        for (x, w), base in zip(new, (cy - 470, cy - 420, cy - 450, cy - 500)):
            d.rectangle((x - 16, base, x + w + 16, base + 10), fill=(110, 92, 70, A_))
            _house(d, x, base, w, A_, roof=(200, 90, 60))
        p = level0 + (level1 - level0) * eo3(clamp((tl - t_rise) / rise_dur))
        wl = cy - 20 - 230 * p
        xl = 220 - (220 - 380) * (cy - wl) / 260 if cy - wl <= 260 else 380
        xr = 860 - (860 - 700) * (cy - wl) / 260 if cy - wl <= 260 else 700
        xl, xr = max(0, xl - 30), min(1080, xr + 30)
        d.polygon([(xl, wl), (xr, wl), (880, cy), (200, cy)], fill=(40, 120, 170, int(A_ * 0.82)))
        for k in range(6):
            xx = xl + 20 + ((k * 97 + tl * 60) % max(40, xr - xl - 120))
            d.line([(xx, wl + 18), (xx + 60, wl + 18)], fill=(200, 235, 250, int(A_ * 0.7)), width=4)
        d.line([(xl, wl), (xr, wl)], fill=(200, 235, 250, int(A_ * 0.9)), width=4)
    return Dyn(fn)


def sunken_dyn(t_rise=0.0, rise_dur=1.4, cy=1250, t0=0.0):
    """Eski ilçe merkezi: evler yükselen baraj suyunun altında kalır (kompakt görünüm)."""
    evler = [(250, 90), (370, 100), (500, 92), (620, 100), (745, 90)]

    def fn(fr, tl, dur):
        a = _g(tl, dur, t0)
        if a <= 0:
            return
        A_ = int(255 * a)
        d = ImageDraw.Draw(fr, 'RGBA')
        d.polygon([(150, cy), (200, cy - 30), (880, cy - 30), (930, cy)], fill=(120, 100, 76, A_))
        for x, w in evler:
            _house(d, x, cy - 30, w, A_)
        p = eo3(clamp((tl - t_rise) / rise_dur))
        wl = cy - 10 - 190 * p
        d.rectangle((150, wl, 930, cy), fill=(40, 120, 170, int(A_ * 0.85)))
        for k in range(7):
            xx = 170 + ((k * 113 + tl * 70) % 680)
            d.line([(xx, wl + 20), (xx + 60, wl + 20)], fill=(200, 235, 250, int(A_ * 0.7)), width=4)
        d.line([(150, wl), (930, wl)], fill=(200, 235, 250, int(A_ * 0.9)), width=5)
    return Dyn(fn)


def moves_dyn(accent, t0, step=0.32, y=660, n=7):
    """Ev simgesi 1'den 7'ye noktadan noktaya zıplar (7 kez taşınma)."""
    col = hexc(accent)
    xs = [130 + i * 820 / (n - 1) for i in range(n)]
    ys = [y + (40 if i % 2 else -10) for i in range(n)]

    def fn(fr, tl, dur):
        oa = out_alpha(tl, dur)
        a = clamp((tl - t0 + 0.3) / 0.3) * oa
        if a <= 0:
            return
        A_ = int(255 * a)
        d = ImageDraw.Draw(fr, 'RGBA')
        u = max(0.0, tl - t0)
        pos = min(n - 1, u / step)
        i = int(pos)
        f = font(POPB, 36)
        for k in range(n):
            lit = k <= pos + 1e-6
            c = (col[0], col[1], col[2], A_) if lit else (255, 255, 255, int(A_ * 0.3))
            d.ellipse((xs[k] - 16, ys[k] - 16, xs[k] + 16, ys[k] + 16), fill=c)
            if k:
                d.line([(xs[k - 1] + 20, ys[k - 1]), (xs[k] - 20, ys[k])], fill=(255, 255, 255, int(A_ * 0.35)), width=4)
            t = str(k + 1)
            atext(fr, (xs[k] - f.getlength(t) / 2, ys[k] + 26), t, f, (255, 255, 255, int(A_ * (1 if lit else 0.4))))
        fr_ = pos - i
        j = min(n - 1, i + 1)
        hx = xs[i] + (xs[j] - xs[i]) * fr_
        hy = ys[i] + (ys[j] - ys[i]) * fr_ - 130 * math.sin(math.pi * fr_) - 70
        im = emoji_img('\U0001F3E0', 110)
        comp(fr, with_alpha(im, a), hx - im.width / 2, hy - im.height / 2)
    return Dyn(fn)


def dam_dyn(accent, t_measure=None, cy=1220, t0=0.0):
    """Yusufeli: dar vadide çift eğrilikli kemer baraj (önden)."""
    col = hexc(accent)
    top = cy - 600

    def fn(fr, tl, dur):
        a = _g(tl, dur, t0)
        if a <= 0:
            return
        A_ = int(255 * a)
        d = ImageDraw.Draw(fr, 'RGBA')
        d.polygon([(0, top - 60), (150, top - 20), (330, top + 30), (420, cy), (0, cy)], fill=(66, 98, 70, A_))
        d.polygon([(1080, top - 80), (920, top - 30), (750, top + 30), (660, cy), (1080, cy)], fill=(58, 90, 64, A_))
        d.polygon([(0, top - 60), (60, top - 120), (150, top - 20)], fill=(96, 128, 100, A_))
        d.polygon([(1080, top - 80), (1010, top - 140), (920, top - 30)], fill=(88, 120, 92, A_))
        upper = _bez((300, top + 20), (540, top + 70), (780, top + 20), 20)
        lower = _bez((650, cy - 20), (540, cy + 10), (430, cy - 20), 20)
        d.polygon(upper + lower, fill=(206, 208, 204, A_))
        for k in range(1, 6):
            f = k / 6
            l = _bez((300 + 130 * f, top + 20 + (cy - top - 40) * f), (540, top + 70 + (cy - top - 60) * f + 10), (780 - 130 * f, top + 20 + (cy - top - 40) * f), 20)
            d.line(l, fill=(176, 178, 174, A_), width=3)
        d.line(upper, fill=(240, 242, 238, A_), width=10)
        d.rectangle((300, top - 4, 780, top + 18), fill=(60, 130, 170, int(A_ * 0.0)))
        d.polygon([(470, cy - 6), (610, cy - 6), (640, cy + 40), (440, cy + 40)], fill=(50, 120, 160, A_))
        for k in range(4):
            xx = 460 + k * 50 + (tl * 40) % 30
            d.line([(xx, cy + 10), (xx + 20, cy + 30)], fill=(200, 235, 250, int(A_ * 0.7)), width=3)
        if t_measure is not None and tl > t_measure:
            p = eo3((tl - t_measure) / 1.0)
            am = int(255 * clamp((tl - t_measure) / 0.3) * out_alpha(tl, dur))
            mx = 880
            yy = cy - (cy - top - 40) * p
            c = (col[0], col[1], col[2], am)
            d.line([(mx, cy), (mx, yy)], fill=c, width=8)
            d.line([(mx - 18, yy), (mx + 18, yy)], fill=c, width=8)
            d.line([(mx - 18, cy), (mx + 18, cy)], fill=c, width=8)
            d.line([(mx - 20, top + 40), (790, top + 40)], fill=(255, 255, 255, int(am * 0.5)), width=3)
    return Dyn(fn)


def forest_valley_dyn(cy=1200, t0=0.0):
    """Macahel: katman katman ormanlı dağlar, sis ve dere."""
    rng = random.Random(21)
    layers = [
        (cy - 560, (46, 92, 70), [(0, 120), (200, 30), (420, 110), (640, 0), (860, 90), (1080, 20)]),
        (cy - 400, (36, 112, 66), [(0, 40), (180, 130), (400, 20), (620, 120), (840, 30), (1080, 110)]),
        (cy - 230, (28, 132, 62), [(0, 90), (260, 10), (520, 100), (780, 20), (1080, 80)]),
    ]
    trees = []
    for li, (base, colr, prof) in enumerate(layers):
        for _ in range(16 + li * 6):
            trees.append((li, rng.uniform(0, 1080), rng.uniform(0.7, 1.2)))

    def prof_y(base, prof, x):
        for (x0, y0), (x1, y1) in zip(prof, prof[1:]):
            if x0 <= x <= x1:
                return base + y0 + (y1 - y0) * (x - x0) / max(1, x1 - x0)
        return base

    def fn(fr, tl, dur):
        a = _g(tl, dur, t0)
        if a <= 0:
            return
        A_ = int(255 * a)
        d = ImageDraw.Draw(fr, 'RGBA')
        for li, (base, colr, prof) in enumerate(layers):
            pts = [(x, base + y) for x, y in prof]
            d.polygon(pts + [(1080, cy), (0, cy)], fill=(colr[0], colr[1], colr[2], A_))
            dark = (max(0, colr[0] - 18), max(0, colr[1] - 30), max(0, colr[2] - 22), A_)
            for (lj, x, s) in trees:
                if lj != li:
                    continue
                y = prof_y(base, prof, x) + 10 + 30 * s
                h = (60 + li * 25) * s
                w = h * 0.38
                d.polygon([(x - w, y), (x + w, y), (x, y - h)], fill=dark)
                d.polygon([(x - w * 0.75, y - h * 0.35), (x + w * 0.75, y - h * 0.35), (x, y - h * 1.15)], fill=dark)
            mx = (tl * (20 + li * 10) + li * 300) % 1400 - 300
            for j in range(4):
                e = 26 - j * 6
                d.ellipse((mx - j * 40, base + 70 - e, mx + 620 + j * 40, base + 70 + e), fill=(255, 255, 255, int(A_ * 0.05)))
    return Dyn(fn)


def hamsi_bread_dyn(cx=540, cy=900, r=230, t0=0.0):
    """Hopa hamsili ekmeği: tepside mısır ekmeği, içinden hamsiler görünüyor."""
    fish = [(-130, -50, -20), (-10, -95, 12), (110, -45, -12), (-70, 55, 22), (70, 65, -24), (175, 25, 30), (-180, 30, -32)]

    def hamsi(d, x, y, ang, s, A_):
        L, Hh = 104 * s, 22 * s
        ca, sa = math.cos(math.radians(ang)), math.sin(math.radians(ang))
        R = lambda px, py: (x + px * ca - py * sa, y + px * sa + py * ca)
        body = [R(-L / 2 + L * k / 12, -Hh * math.sin(math.pi * k / 12)) for k in range(13)]
        body += [R(L / 2 - L * k / 12, Hh * 0.8 * math.sin(math.pi * k / 12)) for k in range(13)]
        d.polygon(body, fill=(150, 170, 190, A_))
        d.polygon([R(L / 2 - 4, 0), R(L / 2 + 22 * s, -14 * s), R(L / 2 + 22 * s, 14 * s)], fill=(120, 140, 162, A_))
        d.line([R(-L / 2 + 8, -2), R(L / 2 - 6, -2)], fill=(210, 225, 238, A_), width=max(2, int(3 * s)))
        ex, ey = R(-L / 2 + 12 * s, -3 * s)
        d.ellipse((ex - 3 * s, ey - 3 * s, ex + 3 * s, ey + 3 * s), fill=(30, 30, 40, A_))

    def fn(fr, tl, dur):
        u = tl - t0
        if u <= 0:
            return
        a = clamp(u / 0.25) * out_alpha(tl, dur)
        A_ = int(255 * a)
        s = 0.75 + 0.25 * eback(min(1.0, u / 0.45))
        R_ = r * s
        d = ImageDraw.Draw(fr, 'RGBA')
        d.ellipse((cx - R_ * 1.18 + 14, cy - R_ * 0.78 + 18, cx + R_ * 1.18 + 14, cy + R_ * 0.78 + 18), fill=(0, 0, 0, int(A_ * 0.35)))
        d.ellipse((cx - R_ * 1.18, cy - R_ * 0.78, cx + R_ * 1.18, cy + R_ * 0.78), fill=(184, 104, 58, A_))
        d.ellipse((cx - R_ * 1.08, cy - R_ * 0.7, cx + R_ * 1.08, cy + R_ * 0.7), fill=(150, 80, 42, A_))
        d.ellipse((cx - R_, cy - R_ * 0.64, cx + R_, cy + R_ * 0.64), fill=(232, 176, 72, A_))
        rng = random.Random(4)
        for _ in range(40):
            px, py = rng.uniform(-0.85, 0.85), rng.uniform(-0.5, 0.5)
            if px * px + (py / 0.64) ** 2 < 0.8:
                d.ellipse((cx + px * R_ - 4, cy + py * R_ - 3, cx + px * R_ + 4, cy + py * R_ + 3), fill=(80, 130, 50, int(A_ * 0.8)))
        for k, (fx, fy, ang) in enumerate(fish):
            if u > 0.25 + k * 0.08:
                hamsi(d, cx + fx * s, cy + fy * s * 0.9, ang, s, int(A_ * clamp((u - 0.25 - k * 0.08) / 0.2)))
    return Dyn(fn)


# ------------------------------------------------------------ Aydın
def _menderes_yol(top, bot, gen=900, n=320, aci=1.9, dalga=2.2):
    """Sinüsle üretilen menderes eğrisi: akış yönü açısı sin ile salınır, kıvrımlar geri döner."""
    x = y = 0.0
    pts = [(0.0, 0.0)]
    for k in range(n):
        th = aci * math.sin(2 * math.pi * dalga * k / n)
        x += math.sin(th)
        y += math.cos(th)
        pts.append((x, y))
    xs, ys = [p[0] for p in pts], [p[1] for p in pts]
    sy = (bot - top) / (max(ys) - min(ys))
    sx = min(sy, gen / max(1e-6, max(xs) - min(xs)))
    mx = (max(xs) + min(xs)) / 2
    return [(540 + (px - mx) * sx, top + (py - min(ys)) * sy) for px, py in pts]


def menderes_dyn(accent, t_draw=None, draw_dur=1.8, top=700, bot=1320, t0=0.0):
    """Büyük Menderes: tarlalar arasında kıvrıla kıvrıla akan nehir. t_draw: nehir baştan sona çizilir.
    Çizim top-60 ile bot+50 arasında."""
    col = hexc(accent)
    yol = _menderes_yol(top + 20, bot - 20)
    rng = random.Random(9)
    tarla = [(rng.uniform(0, W), rng.uniform(top - 30, bot + 10), rng.uniform(90, 200), rng.uniform(40, 80),
              rng.choice([(92, 140, 64), (120, 160, 70), (150, 170, 80), (80, 120, 60), (176, 164, 90)])) for _ in range(34)]
    agac = [(rng.uniform(30, 1050), rng.uniform(top, bot)) for _ in range(26)]

    def fn(fr, tl, dur):
        a = _g(tl, dur, t0)
        if a <= 0:
            return
        A_ = int(255 * a)
        d = ImageDraw.Draw(fr, 'RGBA')
        d.rounded_rectangle((-40, top - 60, W + 40, bot + 50), radius=60, fill=(70, 108, 52, A_))
        for (x, y, w, h, c) in tarla:
            d.rectangle((x - w / 2, y - h / 2, x + w / 2, y + h / 2), fill=c + (A_,))
        for (x, y) in agac:
            d.ellipse((x - 13, y - 13, x + 13, y + 13), fill=(44, 84, 40, A_))
        p = 1.0 if t_draw is None else (eo3(clamp((tl - t_draw) / draw_dur)) if tl > t_draw else 0.0)
        m = int(len(yol) * p)
        if m >= 2:
            seg = yol[:m]
            d.line(seg, fill=(28, 66, 104, A_), width=46, joint='curve')
            d.line(seg, fill=(64, 140, 200, A_), width=32, joint='curve')
            d.line([(x + 4, y - 4) for x, y in seg], fill=(170, 214, 244, int(A_ * 0.8)), width=6, joint='curve')
            if p < 1.0:
                hx, hy = seg[-1]
                r = 18 + 4 * math.sin(tl * 10)
                d.ellipse((hx - r, hy - r, hx + r, hy + r), fill=(col[0], col[1], col[2], A_))
    return Dyn(fn)


def tutulma_dyn(cx=540, cy=1000, R=160, t_cover=1.0, t0=0.0, cover_dur=1.4):
    """Güneş tutulması: Ay diski sağdan kayıp Güneş'i örter, taç (korona) parlar."""
    def fn(fr, tl, dur):
        a = _g(tl, dur, t0)
        if a <= 0:
            return
        A_ = int(255 * a)
        p = eo3(clamp((tl - t_cover) / cover_dur)) if tl > t_cover else 0.0
        gl = blob('#FFD27A', int(R * 3.4), 0.9)
        comp(fr, with_alpha(gl, a * (0.55 + 0.35 * p)), cx - gl.width / 2, cy - gl.height / 2)
        d = ImageDraw.Draw(fr, 'RGBA')
        for k in range(18):
            ang = k * math.pi * 2 / 18 + tl * 0.3
            r1, r2 = R * 1.1, R * (1.32 + 0.08 * math.sin(tl * 4 + k))
            d.line([(cx + r1 * math.cos(ang), cy + r1 * math.sin(ang)), (cx + r2 * math.cos(ang), cy + r2 * math.sin(ang))],
                   fill=(255, 214, 110, int(A_ * (1 - 0.5 * p))), width=8)
        d.ellipse((cx - R, cy - R, cx + R, cy + R), fill=(255, 204, 72, A_))
        d.ellipse((cx - R * 0.8, cy - R * 0.8, cx + R * 0.8, cy + R * 0.8), fill=(255, 226, 120, A_))
        if p > 0.85:
            k = (p - 0.85) / 0.15
            d.ellipse((cx - R * 1.04, cy - R * 1.04, cx + R * 1.04, cy + R * 1.04), outline=(255, 250, 230, int(A_ * k)), width=10)
        mx = cx + R * 2.4 * (1 - p)
        d.ellipse((mx - R, cy - R, mx + R, cy + R), fill=(16, 14, 28, A_), outline=(70, 66, 96, A_), width=4)
    return Dyn(fn)


def tetrapylon_dyn(accent, cy=1100, t0=0.0, s=1.0):
    """Afrodisias Tetrapylonu'nu andıran anıtsal kapı: dört sütun, ortada kemerli kırık alınlık.
    cy: zemin çizgisi. Çizim cy-740*s ile cy+40*s arasında (s: ölçek)."""
    col = hexc(accent)
    rng = random.Random(21)
    blok = [(rng.uniform(60, 1020), rng.uniform(4, 34), rng.uniform(20, 46)) for _ in range(9)]
    X = lambda x: 540 + (x - 540) * s
    Y = lambda y: cy + y * s

    def R(x0, y0, x1, y1):
        return (X(x0), Y(y0), X(x1), Y(y1))

    def fn(fr, tl, dur):
        a = _g(tl, dur, t0)
        if a <= 0:
            return
        A_ = int(255 * a)
        d = ImageDraw.Draw(fr, 'RGBA')
        mermer, golge, koyu = (232, 224, 210, A_), (196, 186, 170, A_), (120, 108, 96, A_)
        w = lambda v: max(2, int(v * s))
        d.rectangle((0, cy, W, Y(40)), fill=(110, 96, 70, A_))
        for (x, y, r) in blok:
            d.rectangle(R(x - r, y - r * 0.5, x + r, y + r * 0.5), fill=golge)
        d.rectangle(R(130, -30, 950, 0), fill=golge)
        d.rectangle(R(150, -52, 930, -30), fill=mermer)
        for x in (250, 430, 650, 830):
            d.rectangle(R(x, -440, x + 34, -52), fill=(176, 166, 150, A_))
        for i, x in enumerate((190, 370, 660, 840)):
            d.rectangle(R(x, -440, x + 54, -52), fill=mermer)
            if i in (0, 3):
                for k in range(10):
                    yy = -430 + k * 38
                    d.line([(X(x + 2), Y(yy + 24)), (X(x + 52), Y(yy))], fill=golge, width=w(5))
            else:
                for k in range(3):
                    d.line([(X(x + 12 + k * 15), Y(-430)), (X(x + 12 + k * 15), Y(-60))], fill=golge, width=w(4))
            d.rectangle(R(x - 12, -466, x + 66, -440), fill=mermer)
            d.rectangle(R(x - 6, -62, x + 60, -52), fill=golge)
        d.rectangle(R(168, -506, 446, -466), fill=mermer)
        d.rectangle(R(634, -506, 912, -466), fill=mermer)
        d.polygon([(X(150), Y(-506)), (X(930), Y(-506)), (X(540), Y(-690))], fill=mermer)
        d.polygon([(X(200), Y(-520)), (X(880), Y(-520)), (X(540), Y(-672))], fill=golge)
        d.pieslice(R(420, -640, 660, -400), 180, 360, fill=koyu)
        d.rectangle(R(420, -520, 660, -466), fill=koyu)
        d.arc(R(410, -650, 670, -390), 180, 360, fill=mermer, width=w(26))
        for k, (sx, sy) in enumerate([(250, -560), (830, -580), (540, -730)]):
            tw = 0.5 + 0.5 * math.sin(tl * 5 + k * 2)
            r = (6 + 8 * tw) * s
            px, py = X(sx), Y(sy)
            d.line([(px - r * 2, py), (px + r * 2, py)], fill=(col[0], col[1], col[2], int(A_ * tw)), width=3)
            d.line([(px, py - r * 2), (px, py + r * 2)], fill=(col[0], col[1], col[2], int(A_ * tw)), width=3)
    return Dyn(fn)


def _incir_govde(cx, cy, r):
    """İncir silueti: yuvarlak alt, daralan boyun."""
    pts = []
    for k in range(48):
        t = 2 * math.pi * k / 48
        x, y = math.sin(t), -math.cos(t)
        w = 1.0 if y > -0.2 else 1.0 - 0.62 * ((-0.2 - y) / 0.8) ** 0.9
        yy = y * (1.0 if y > 0 else 1.32)
        pts.append((cx + x * r * w, cy + yy * r))
    return pts


def incir_dyn(cx=540, cy=720, r=140, t0=0.0, t_cut=None):
    """Bir bütün mor incir; t_cut'ta yanında ikiye bölünmüş incir (pembe içi, çekirdekler) belirir.
    Çizim cy-1.6r ile cy+r arasında; yatayda cx-2.3r ile cx+2.3r arası."""
    rng = random.Random(5)
    cekirdek = [(rng.uniform(-0.6, 0.6), rng.uniform(-0.75, 0.55)) for _ in range(46)]

    def fig(d, x, y, R, A_, kesik=False):
        d.polygon(_incir_govde(x + 8, y + 12, R), fill=(0, 0, 0, int(A_ * 0.3)))
        if kesik:
            d.polygon(_incir_govde(x, y, R), fill=(128, 70, 110, A_))
            d.polygon(_incir_govde(x, y + R * 0.03, R * 0.9), fill=(240, 214, 176, A_))
            d.polygon(_incir_govde(x, y + R * 0.08, R * 0.68), fill=(214, 70, 96, A_))
            for (u, v) in cekirdek:
                if u * u + (v / 1.1) ** 2 < 0.42:
                    px, py = x + u * R * 0.95, y + R * 0.1 + v * R * 0.9
                    d.ellipse((px - 4, py - 3, px + 4, py + 3), fill=(250, 220, 150, A_))
        else:
            d.polygon(_incir_govde(x, y, R), fill=(96, 46, 96, A_))
            d.polygon(_incir_govde(x - R * 0.12, y + R * 0.05, R * 0.72), fill=(118, 60, 118, A_))
            d.ellipse((x - R * 0.55, y - R * 0.45, x - R * 0.2, y - R * 0.05), fill=(255, 255, 255, int(A_ * 0.25)))
        d.line([(x, y - R * 1.3), (x + R * 0.12, y - R * 1.55)], fill=(110, 90, 40, A_), width=max(4, int(R * 0.08)))

    def fn(fr, tl, dur):
        u = tl - t0
        if u <= 0:
            return
        A_ = int(255 * clamp(u / 0.25) * out_alpha(tl, dur))
        d = ImageDraw.Draw(fr, 'RGBA')
        # yaprak
        pts = []
        for k in range(60):
            t = 2 * math.pi * k / 60
            rr = r * 1.2 * (0.62 + 0.38 * abs(math.cos(2.5 * t)))
            pts.append((cx + rr * math.sin(t), cy - r * 0.35 - rr * math.cos(t) * 0.8))
        d.polygon(pts, fill=(60, 120, 56, int(A_ * 0.85)))
        for k in range(5):
            t = -math.pi / 2 + k * math.pi / 4
            d.line([(cx, cy - r * 0.35), (cx + r * 1.1 * math.cos(t), cy - r * 0.35 + r * 0.9 * math.sin(t))],
                   fill=(90, 160, 80, int(A_ * 0.7)), width=4)
        s = 0.75 + 0.25 * eback(min(1.0, u / 0.45))
        kes = t_cut is not None and tl > t_cut
        fig(d, cx - (r * 1.15 if kes else 0), cy, r * s, A_)
        if kes:
            v = tl - t_cut
            sk = 0.7 + 0.3 * eback(min(1.0, v / 0.4))
            fig(d, cx + r * 1.15, cy, r * sk, int(A_ * clamp(v / 0.25)), kesik=True)
    return Dyn(fn)


def halka_dyn(color, pct, cx=540, cy=1110, R=150, w=36, t0=0.3, dolum=1.4):
    """Yüzde halkası; t0 anında belirir ve dolar (ring_dyn'in sonradan beliren hâli)."""
    col = hexc(color)
    cache = {}

    def fn(fr, tl, dur):
        a = clamp((tl - t0) / 0.3) * out_alpha(tl, dur)
        if a <= 0:
            return
        d = ImageDraw.Draw(fr, 'RGBA')
        d.ellipse((cx - R, cy - R, cx + R, cy + R), outline=(255, 255, 255, int(50 * a)), width=w)
        p = eo3((tl - t0) / dolum)
        if p > 0:
            d.arc((cx - R, cy - R, cx + R, cy + R), -90, -90 + 360 * pct / 100 * p, fill=(col[0], col[1], col[2], int(255 * a)),
                  width=w)
        t = f'%{int(round(pct * p))}'
        if t not in cache:
            cache[t] = text_img(t, ANTON, int(R * 0.6), color=color)
        im = cache[t]
        comp(fr, with_alpha(im, a), cx - im.width / 2, cy - im.height / 2)
    return Dyn(fn)
