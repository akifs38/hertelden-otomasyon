from hikaye import *
from videos4 import _a

# Anadolu Efsaneleri (devam): Kız Kulesi çizimleri. Karakterler yüzsüz/sembolik.


def prenses(d, x, base, s, A_, elbise=(196, 72, 118), sac=(58, 36, 24)):
    """Yüzsüz prenses: uzun saç, kabarık etek, küçük taç."""
    h = 210 * s
    hr = 28 * s
    hy = base - h + 18 * s
    # saç (başın arkasında, omuzlara iner)
    d.rounded_rectangle((x - hr * 1.2, hy - hr * 0.9, x + hr * 1.2, hy + hr * 2.6), radius=int(hr), fill=sac + (A_,))
    # gövde + etek
    d.polygon([(x - 26 * s, base - h + 52 * s), (x + 26 * s, base - h + 52 * s), (x + 18 * s, base - 120 * s),
               (x - 18 * s, base - 120 * s)], fill=elbise + (A_,))
    d.polygon([(x - 18 * s, base - 122 * s), (x + 18 * s, base - 122 * s), (x + 62 * s, base), (x - 62 * s, base)],
              fill=elbise + (A_,))
    d.line([(x - 20 * s, base - 120 * s), (x + 20 * s, base - 120 * s)], fill=(240, 200, 90, A_), width=max(2, int(6 * s)))
    ay = base - h + 70 * s
    for sg in (-1, 1):
        ex, ey = x + sg * 44 * s, ay + 62 * s
        d.line([(x + sg * 24 * s, ay), (ex, ey)], fill=elbise + (A_,), width=max(3, int(12 * s)))
        d.ellipse((ex - 7 * s, ey - 7 * s, ex + 7 * s, ey + 7 * s), fill=TEN + (A_,))
    d.ellipse((x - hr, hy - hr, x + hr, hy + hr), fill=TEN + (A_,))
    d.pieslice((x - hr - 2, hy - hr - 4, x + hr + 2, hy + hr * 0.5), 180, 360, fill=sac + (A_,))
    d.polygon([(x - hr * 0.6, hy - hr * 0.9), (x - hr * 0.6, hy - hr * 1.45), (x - hr * 0.2, hy - hr * 1.15), (x, hy - hr * 1.6),
               (x + hr * 0.2, hy - hr * 1.15), (x + hr * 0.6, hy - hr * 1.45), (x + hr * 0.6, hy - hr * 0.9)],
              fill=(244, 202, 70, A_))


def kisi_dyn(x, base, s, govde, t0=0.0, tip='genc', kol=0.0, prenses_mi=False):
    """Tek bir karakteri (kisi ya da prenses) zamanla beliren çizim olarak verir."""
    def fn(fr, tl, dur):
        u = tl - t0
        if u <= 0:
            return
        A_ = int(255 * clamp(u / 0.3) * out_alpha(tl, dur))
        sc = s * (0.85 + 0.15 * eback(u / 0.4))
        d = ImageDraw.Draw(fr, 'RGBA')
        if prenses_mi:
            prenses(d, x, base, sc, A_, elbise=govde)
        else:
            kisi(d, x, base, sc, govde, A_, tip=tip, kol=kol)
    return Dyn(fn)


def _kucuk_yilan(d, cx, cy, r, A_, faz=0.0, renk=(64, 168, 84)):
    """Kürenin içinde S biçiminde kıvrılan yılan: solda ince kuyruk, sağda başı havada."""
    pts = []
    n = 34
    for k in range(n):
        q = k / (n - 1)
        x = cx - r * 0.72 + q * r * 1.22
        y = cy + r * 0.12 + math.sin(q * 3.0 * math.pi + 0.15 * math.sin(faz)) * r * 0.26 * (0.5 + 0.5 * q)
        pts.append((x, y))
    hx, hy = pts[-1][0] + r * 0.06, pts[-1][1] - r * 0.30
    pts += [(pts[-1][0] + (hx - pts[-1][0]) * f, pts[-1][1] + (hy - pts[-1][1]) * f) for f in (0.33, 0.66)]
    kal = lambda k: r * (0.05 + 0.11 * min(1.0, k / (n * 0.7)))
    for k, (px, py) in enumerate(pts):
        rr = kal(k) + r * 0.025
        d.ellipse((px - rr, py - rr, px + rr, py + rr), fill=(20, 60, 30, A_))
    for k, (px, py) in enumerate(pts):
        rr = kal(k)
        d.ellipse((px - rr, py - rr, px + rr, py + rr), fill=renk + (A_,))
    for k in range(4, len(pts) - 2, 4):
        px, py = pts[k]
        rr = kal(k) * 0.45
        d.ellipse((px - rr, py - rr, px + rr, py + rr), fill=(226, 196, 70, A_))
    # baş
    d.ellipse((hx - r * 0.22, hy - r * 0.15, hx + r * 0.22, hy + r * 0.15), fill=(20, 60, 30, A_))
    d.ellipse((hx - r * 0.19, hy - r * 0.12, hx + r * 0.19, hy + r * 0.12), fill=renk + (A_,))
    d.ellipse((hx + r * 0.02, hy - r * 0.08, hx + r * 0.10, hy), fill=(250, 230, 120, A_))
    d.ellipse((hx + r * 0.05, hy - r * 0.065, hx + r * 0.08, hy - r * 0.015), fill=(10, 10, 10, A_))
    w = max(2, int(r * 0.03))
    d.line([(hx + r * 0.18, hy + r * 0.03), (hx + r * 0.30, hy + r * 0.03)], fill=(220, 50, 50, A_), width=w)
    d.line([(hx + r * 0.30, hy + r * 0.03), (hx + r * 0.36, hy - r * 0.02)], fill=(220, 50, 50, A_), width=w)
    d.line([(hx + r * 0.30, hy + r * 0.03), (hx + r * 0.36, hy + r * 0.08)], fill=(220, 50, 50, A_), width=w)


def kahin_dyn(cx=540, cy=1080, s=1.0, t0=0.0, t_yilan=None, ac='#FFC857'):
    """Kukuletalı, yüzsüz kâhin; elleri arasında parlayan bir küre. t_yilan: kürede yılan belirir.
    (cx, cy) kürenin merkezi; çizim cy-360*s ile cy+300*s arasında kalır."""
    rng = random.Random(11)
    yildiz = [(rng.uniform(-1, 1), rng.uniform(-1, 1), rng.uniform(0, 6.28)) for _ in range(10)]

    def fn(fr, tl, dur):
        a = _a(tl, dur, t0)
        if a <= 0:
            return
        A_ = int(255 * a)
        R = 118 * s
        # arka parıltı
        g = 0.55 + 0.15 * math.sin(tl * 3)
        renk = '#9FE3B0' if (t_yilan is not None and tl > t_yilan) else '#9CC8FF'
        gl = blob(renk, 520, 0.7)
        sz = int(520 * s)
        comp(fr, with_alpha(gl.resize((sz, sz)), g * a), cx - sz / 2, cy - sz / 2)
        d = ImageDraw.Draw(fr, 'RGBA')
        cub = (54, 34, 78)
        # cübbe
        d.polygon([(cx - 92 * s, cy - 175 * s), (cx + 92 * s, cy - 175 * s), (cx + 175 * s, cy + 300 * s),
                   (cx - 175 * s, cy + 300 * s)], fill=cub + (A_,))
        d.line([(cx, cy + 90 * s), (cx, cy + 300 * s)], fill=(40, 24, 58, A_), width=max(2, int(6 * s)))
        d.rectangle((cx - 175 * s, cy + 270 * s, cx + 175 * s, cy + 300 * s), fill=(200, 160, 70, A_))
        # kukuleta
        d.polygon([(cx - 92 * s, cy - 170 * s), (cx - 84 * s, cy - 290 * s), (cx, cy - 362 * s), (cx + 84 * s, cy - 290 * s),
                   (cx + 92 * s, cy - 170 * s)], fill=(66, 42, 94, A_))
        d.ellipse((cx - 50 * s, cy - 300 * s, cx + 50 * s, cy - 186 * s), fill=(12, 8, 18, A_))
        # kollar
        for sg in (-1, 1):
            d.polygon([(cx + sg * 80 * s, cy - 160 * s), (cx + sg * 126 * s, cy - 120 * s), (cx + sg * 146 * s, cy + 20 * s),
                       (cx + sg * 104 * s, cy + 40 * s)], fill=(66, 42, 94, A_))
            d.ellipse((cx + sg * 122 * s - 20 * s, cy - 4 * s, cx + sg * 122 * s + 20 * s, cy + 36 * s), fill=TEN + (A_,))
        # küre
        d.ellipse((cx - R, cy - R, cx + R, cy + R), fill=(150, 200, 255, int(A_ * 0.55)), outline=(220, 240, 255, A_),
                  width=max(2, int(5 * s)))
        d.rounded_rectangle((cx - R * 0.7, cy + R * 0.85, cx + R * 0.7, cy + R * 1.12), radius=int(10 * s), fill=(200, 160, 70, A_))
        if t_yilan is not None and tl > t_yilan:
            u = tl - t_yilan
            ay = int(255 * clamp(u / 0.35) * a)
            _kucuk_yilan(d, cx, cy, R * (0.8 + 0.2 * eback(u / 0.5)), ay, faz=tl * 3)
        d.ellipse((cx - R * 0.62, cy - R * 0.74, cx - R * 0.26, cy - R * 0.42), fill=(255, 255, 255, int(A_ * 0.5)))
        # kıvılcımlar
        col = hexc(ac)
        for (ux, uy, ph) in yildiz:
            tw = 0.5 + 0.5 * math.sin(tl * 5 + ph)
            x, y = cx + ux * R * 1.9, cy - R * 0.4 + uy * R * 1.3
            r = (3 + 5 * tw) * s
            d.line([(x - r * 2, y), (x + r * 2, y)], fill=(col[0], col[1], col[2], int(A_ * tw)), width=2)
            d.line([(x, y - r * 2), (x, y + r * 2)], fill=(col[0], col[1], col[2], int(A_ * tw)), width=2)
    return Dyn(fn)


def bizans_saray_dyn(t0=0.0, base=1300, t_kral=None, t_kiz=None):
    """Kubbeli saray; önünde kral ve kızı (yüzsüz). Çizim base-520 ile base+150 arasında."""
    def fn(fr, tl, dur):
        a = _a(tl, dur, t0)
        if a <= 0:
            return
        A_ = int(255 * a)
        d = ImageDraw.Draw(fr, 'RGBA')
        tas, koyu, kubbe = (214, 186, 140, A_), (176, 146, 104, A_), (120, 132, 156, A_)
        d.rectangle((0, base, W, base + 150), fill=(96, 74, 56, A_))
        d.rectangle((140, base - 300, 940, base), fill=tas)
        d.rectangle((130, base - 318, 950, base - 300), fill=koyu)
        # orta kubbe ve kasnak
        d.rectangle((390, base - 380, 690, base - 318), fill=koyu)
        for k in range(7):
            wx = 405 + k * 41
            d.rectangle((wx, base - 368, wx + 18, base - 334), fill=(70, 56, 44, A_))
        d.pieslice((380, base - 530, 700, base - 230), 180, 360, fill=kubbe)
        d.arc((380, base - 530, 700, base - 230), 200, 340, fill=(160, 172, 196, A_), width=6)
        # yan kubbeler
        for x0 in (170, 770):
            d.pieslice((x0, base - 420, x0 + 140, base - 280), 180, 360, fill=kubbe)
        # kemerli pencereler
        for k in range(7):
            x = 175 + k * 110
            d.rectangle((x, base - 230, x + 60, base - 120), fill=(64, 50, 40, A_))
            d.pieslice((x, base - 260, x + 60, base - 200), 180, 360, fill=(64, 50, 40, A_))
        # sütunlar
        for k in range(8):
            x = 150 + k * 110
            d.rectangle((x, base - 110, x + 22, base), fill=(232, 214, 180, A_))
        # flamalar
        for x in (150, 930):
            d.line([(x, base - 318), (x, base - 420)], fill=(110, 80, 50, A_), width=5)
            w = 8 * math.sin(tl * 4 + x)
            d.polygon([(x, base - 420), (x + 70, base - 405 + w), (x, base - 388)], fill=(150, 40, 70, A_))
        if t_kral is not None and tl > t_kral:
            u = tl - t_kral
            kisi(d, 430, base + 70, 1.55 * (0.85 + 0.15 * eback(u / 0.4)), (120, 36, 60),
                 int(255 * clamp(u / 0.3) * out_alpha(tl, dur)), tip='kral')
        if t_kiz is not None and tl > t_kiz:
            u = tl - t_kiz
            prenses(d, 650, base + 70, 1.35 * (0.85 + 0.15 * eback(u / 0.4)), int(255 * clamp(u / 0.3) * out_alpha(tl, dur)))
    return Dyn(fn)


def _kule_ciz(d, cx, cy, A_, isik=1.0):
    """Kız Kulesi: kaya üstünde taş platform, beyaz kule, fener ve külah çatı. cy: deniz çizgisi."""
    beyaz, gri = (236, 232, 222, A_), (196, 190, 178, A_)
    d.rectangle((cx - 130, cy - 20, cx + 130, cy + 64), fill=gri)
    d.rectangle((cx - 130, cy - 32, cx + 130, cy - 20), fill=(170, 164, 150, A_))
    d.rectangle((cx - 92, cy - 120, cx + 92, cy - 20), fill=beyaz)
    d.polygon([(cx - 104, cy - 120), (cx + 104, cy - 120), (cx + 80, cy - 150), (cx - 80, cy - 150)], fill=(120, 128, 140, A_))
    for k in range(4):
        wx = cx - 76 + k * 42
        d.rectangle((wx, cy - 96, wx + 20, cy - 56), fill=(70, 80, 100, A_))
    d.rectangle((cx - 40, cy - 360, cx + 40, cy - 150), fill=beyaz)
    for k in range(3):
        d.rectangle((cx - 9, cy - 330 + k * 60, cx + 9, cy - 300 + k * 60), fill=(70, 80, 100, A_))
    d.rectangle((cx - 50, cy - 372, cx + 50, cy - 360), fill=gri)
    d.rectangle((cx - 34, cy - 418, cx + 34, cy - 372), fill=(255, 226, 140, int(A_ * (0.55 + 0.45 * isik))))
    for k in range(3):
        d.line([(cx - 34 + k * 34, cy - 418), (cx - 34 + k * 34, cy - 372)], fill=(90, 90, 100, A_), width=3)
    d.polygon([(cx - 46, cy - 418), (cx + 46, cy - 418), (cx, cy - 500)], fill=(120, 128, 140, A_))
    d.line([(cx, cy - 500), (cx, cy - 530)], fill=(120, 128, 140, A_), width=4)


def kizkulesi_dyn(t0=0.0, cy=1200, kule=None, t_soru=None, isik=False, ac='#FFC857'):
    """Boğaz: uzak kıyılar, deniz, küçük kayalık ada.
    kule: None (kule yok), 'tam' (kule hazır) ya da bir sayı (o anda kule aşağıdan yukarı yükselir).
    t_soru: adanın üstünde parlayan '?' belirir. isik: fener yanar, denize yansır.
    Çizim cy-530 (kule ucu) ile 1480 arasında; kule yoksa cy-100 ile 1480 arası."""
    col = hexc(ac)
    tmp = {}

    def fn(fr, tl, dur):
        a = _a(tl, dur, t0)
        if a <= 0:
            return
        A_ = int(255 * a)
        d = ImageDraw.Draw(fr, 'RGBA')
        # uzak kıyılar
        d.polygon([(0, cy), (0, cy - 96), (90, cy - 120), (210, cy - 90), (330, cy - 60), (380, cy)], fill=(28, 44, 72, A_))
        d.polygon([(690, cy), (760, cy - 70), (880, cy - 104), (980, cy - 88), (1080, cy - 120), (1080, cy)], fill=(28, 44, 72, A_))
        for k in range(9):
            lx = 30 + k * 38 if k < 5 else 760 + (k - 5) * 70
            ly = cy - 40 - (k * 13) % 30
            d.ellipse((lx - 3, ly - 3, lx + 3, ly + 3), fill=(255, 220, 140, int(A_ * 0.7)))
        # deniz
        d.rectangle((0, cy, W, 1480), fill=(18, 58, 104, A_))
        d.rectangle((0, cy, W, cy + 50), fill=(30, 78, 130, A_))
        for k in range(14):
            yy = cy + 40 + (k * 37) % 200
            xx = (k * 173 + tl * (30 + k % 3 * 12)) % (W + 160) - 80
            d.line([(xx, yy), (xx + 70, yy)], fill=(150, 196, 236, int(A_ * 0.45)), width=4)
        # kayalık ada
        d.polygon([(375, cy + 128), (395, cy + 92), (445, cy + 66), (530, cy + 54), (620, cy + 60),
                  (680, cy + 90), (705, cy + 128)], fill=(84, 74, 66, A_))
        d.polygon([(445, cy + 70), (530, cy + 58), (600, cy + 64), (560, cy + 84), (480, cy + 86)], fill=(116, 104, 92, A_))
        d.line([(360, cy + 132), (720, cy + 132)], fill=(190, 220, 245, int(A_ * 0.5)), width=4)
        # kule
        p = 0.0
        if kule == 'tam':
            p = 1.0
        elif isinstance(kule, (int, float)) and tl > kule:
            p = eo3((tl - kule) / 1.6)
        if p > 0:
            if 'kat' not in tmp:
                kat = Image.new('RGBA', (360, 620), (0, 0, 0, 0))
                _kule_ciz(ImageDraw.Draw(kat, 'RGBA'), 180, 540, 255)
                tmp['kat'] = kat
            kat = tmp['kat']
            hgt = int(620 * p)
            if hgt > 2:
                parca = kat.crop((0, 620 - hgt, 360, 620))
                comp(fr, with_alpha(parca, a), 540 - 180, cy + 60 + 20 - hgt)
            if isik and p >= 1.0:
                g = (0.65 + 0.35 * math.sin(tl * 4)) * a
                comp(fr, with_alpha(blob('#FFE39A', 300, 0.9), g), 540 - 150, cy + 80 - 540 + 145 - 150)
                for k in range(6):
                    yy = cy + 150 + k * 40
                    w = 60 - k * 8
                    d.line([(540 - w, yy), (540 + w, yy)], fill=(255, 226, 140, int(120 * g)), width=5)
        if t_soru is not None and tl > t_soru:
            u = tl - t_soru
            aq = clamp(u / 0.3) * a
            sq = 0.6 + 0.4 * eback(u / 0.45)
            fq = font(ANTON, int(230 * sq))
            comp(fr, with_alpha(blob(ac, 360, 0.6), aq * (0.7 + 0.3 * math.sin(tl * 4))), 540 - 180, cy - 160 - 180)
            atext(fr, (540 - fq.getlength('?') / 2, cy - 160 - 150 * sq), '?', fq, (col[0], col[1], col[2], int(255 * aq)))
    return Dyn(fn)
