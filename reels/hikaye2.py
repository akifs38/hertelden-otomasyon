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


# ------------------------------------------------------------ Kız Kulesi 2: kule odası, kayık, meyve sepeti
def kule_oda_dyn(t0=0.0, cy=1150, t_prenses=0.1, ac='#FFC857'):
    """Kulenin içi: taş duvar, kemerli pencereden gece Boğaz'ı; önde yüzsüz prenses.
    Çizim cy-470 ile cy+330 arasında (en fazla 1480)."""
    col = hexc(ac)

    def fn(fr, tl, dur):
        a = _a(tl, dur, t0)
        if a <= 0:
            return
        A_ = int(255 * a)
        d = ImageDraw.Draw(fr, 'RGBA')
        # taş duvar
        d.rectangle((0, cy - 470, W, cy + 250), fill=(70, 62, 78, A_))
        for r in range(8):
            yy = cy - 470 + r * 90
            for c in range(7):
                ox = c * 180 + (90 if r % 2 else 0) - 60
                d.rectangle((ox, yy, ox + 176, yy + 86), outline=(56, 48, 64, A_), width=4)
        # pencere içi: gece göğü, uzak kıyı, deniz
        x0, x1, ust, alt = 540, 920, cy - 400, cy + 60
        d.rectangle((x0, ust + 190, x1, alt), fill=(16, 34, 70, A_))
        d.pieslice((x0, ust, x1, ust + 380), 180, 360, fill=(16, 34, 70, A_))
        d.ellipse((x1 - 120, ust + 110, x1 - 70, ust + 160), fill=(250, 240, 200, A_))
        d.polygon([(x0, alt - 120), (x0 + 90, alt - 150), (x0 + 200, alt - 128), (x0 + 300, alt - 160), (x1, alt - 140),
                   (x1, alt - 100), (x0, alt - 100)], fill=(30, 46, 76, A_))
        for k in range(7):
            lx = x0 + 30 + k * 52
            d.ellipse((lx - 3, alt - 125 - (k * 11) % 20, lx + 3, alt - 119 - (k * 11) % 20), fill=(255, 220, 140, int(A_ * 0.8)))
        d.rectangle((x0, alt - 100, x1, alt), fill=(22, 62, 108, A_))
        for k in range(6):
            yy = alt - 86 + k * 15
            xx = x0 + (k * 97 + tl * (26 + 8 * k)) % (x1 - x0 - 70)
            d.line([(xx, yy), (xx + 60, yy)], fill=(150, 196, 236, int(A_ * 0.5)), width=3)
        d.line([(x1 - 95, alt - 96), (x1 - 95, alt - 4)], fill=(250, 240, 200, int(A_ * 0.35)), width=10)
        # pencere çerçevesi ve denizlik
        d.arc((x0 - 9, ust - 9, x1 + 9, ust + 389), 180, 360, fill=(150, 136, 120, A_), width=18)
        d.line([(x0 - 9, ust + 190), (x0 - 9, alt)], fill=(150, 136, 120, A_), width=18)
        d.line([(x1 + 9, ust + 190), (x1 + 9, alt)], fill=(150, 136, 120, A_), width=18)
        d.rectangle((x0 - 30, alt, x1 + 30, alt + 34), fill=(170, 154, 136, A_))
        # mum (pencere önünde)
        d.rectangle((x0 + 20, alt - 54, x0 + 40, alt), fill=(240, 230, 210, A_))
        fl = 1 + 0.15 * math.sin(tl * 11)
        d.ellipse((x0 + 22, alt - 80 * fl, x0 + 38, alt - 52), fill=(255, 200, 90, A_))
        comp(fr, with_alpha(blob('#FFD27A', 260, 0.7), a * (0.75 + 0.25 * math.sin(tl * 7))), x0 + 30 - 130, alt - 66 - 130)
        d = ImageDraw.Draw(fr, 'RGBA')
        # zemin (cy+250 ile cy+330 arası; 1480'i geçmez)
        zt, za = cy + 250, min(1480, cy + 330)
        d.rectangle((0, zt, W, za), fill=(74, 52, 40, A_))
        for k in range(1, 4):
            d.line([(0, zt + k * 20), (W, zt + k * 20)], fill=(60, 42, 32, A_), width=3)
        d.ellipse((160, zt + 18, 460, za - 6), fill=(col[0], col[1], col[2], int(A_ * 0.35)))
        if t_prenses is not None and tl > t_prenses:
            u = tl - t_prenses
            ap = int(255 * clamp(u / 0.3) * out_alpha(tl, dur))
            prenses(d, 310, zt + 46, 1.45 * (0.85 + 0.15 * eback(u / 0.4)), ap)
    return Dyn(fn)


def sepet_ciz(d, cx, cy, s, A_, goz=0.0, tl=0.0):
    """Hasır sepet, içinde üzüm, elma ve armut. goz>0: meyvelerin arasından iki küçük sarı göz bakar."""
    # sap
    d.arc((cx - 120 * s, cy - 210 * s, cx + 120 * s, cy + 50 * s), 180, 360, fill=(150, 104, 52, A_), width=max(4, int(16 * s)))
    # meyveler (sepetin üstünden taşar)
    d.ellipse((cx - 70 * s, cy - 92 * s, cx + 50 * s, cy + 10 * s), fill=(70, 150, 60, A_))
    d.ellipse((cx + 10 * s, cy - 110 * s, cx + 100 * s, cy - 20 * s), fill=(200, 40, 52, A_))
    d.ellipse((cx + 26 * s, cy - 98 * s, cx + 48 * s, cy - 78 * s), fill=(255, 255, 255, int(A_ * 0.4)))
    d.ellipse((cx - 118 * s, cy - 96 * s, cx - 40 * s, cy - 10 * s), fill=(230, 196, 70, A_))
    d.ellipse((cx - 100 * s, cy - 130 * s, cx - 62 * s, cy - 84 * s), fill=(230, 196, 70, A_))
    for i, (gx, gy) in enumerate([(-30, -70), (-10, -70), (10, -70), (-20, -52), (0, -52), (-10, -34), (20, -52), (30, -70)]):
        r = 17 * s
        x, y = cx + gx * s * 1.4, cy + gy * s * 1.1 - 30 * s
        d.ellipse((x - r, y - r, x + r, y + r), fill=(104, 50, 120, A_))
        d.ellipse((x - r * 0.5, y - r * 0.6, x - r * 0.05, y - r * 0.15), fill=(190, 150, 210, int(A_ * 0.6)))
    d.polygon([(cx - 10 * s, cy - 150 * s), (cx + 40 * s, cy - 170 * s), (cx + 30 * s, cy - 130 * s)], fill=(60, 140, 60, A_))
    if goz > 0:
        ag = int(A_ * goz * (0.75 + 0.25 * math.sin(tl * 8)))
        gx, gy = cx + 34 * s, cy - 32 * s
        d.ellipse((gx - 40 * s, gy - 20 * s, gx + 40 * s, gy + 20 * s), fill=(14, 12, 20, int(A_ * goz)))
        for sg in (-1, 1):
            ex, ey = gx + sg * 17 * s, gy
            d.ellipse((ex - 11 * s, ey - 7 * s, ex + 11 * s, ey + 7 * s), fill=(255, 220, 60, ag))
            d.line([(ex, ey - 6 * s), (ex, ey + 6 * s)], fill=(20, 20, 20, ag), width=max(2, int(3 * s)))
    # hasır gövde
    gov = [(cx - 135 * s, cy), (cx + 135 * s, cy), (cx + 100 * s, cy + 150 * s), (cx - 100 * s, cy + 150 * s)]
    d.polygon(gov, fill=(196, 146, 80, A_))
    for k in range(1, 5):
        yy = cy + k * 30 * s
        w = 135 * s - (35 * s) * k * 30 / 150
        d.line([(cx - w, yy), (cx + w, yy)], fill=(150, 104, 52, A_), width=max(2, int(5 * s)))
    for k in range(-4, 5):
        d.line([(cx + k * 30 * s, cy), (cx + k * 22 * s, cy + 150 * s)], fill=(160, 114, 60, A_), width=max(2, int(4 * s)))
    d.rounded_rectangle((cx - 145 * s, cy - 12 * s, cx + 145 * s, cy + 14 * s), radius=int(12 * s), fill=(170, 120, 62, A_))


def sepet_dyn(cx=540, cy=1100, s=1.0, t0=0.0, t_goz=None):
    """Meyve sepeti; t_goz verilirse meyvelerin arasından iki göz belirir (merak anı).
    Çizim cy-215*s ile cy+150*s arasında."""
    def fn(fr, tl, dur):
        u = tl - t0
        if u <= 0:
            return
        A_ = int(255 * clamp(u / 0.3) * out_alpha(tl, dur))
        sc = s * (0.8 + 0.2 * eback(min(1.0, u / 0.45)))
        g = 0.0 if t_goz is None or tl < t_goz else clamp((tl - t_goz) / 0.4)
        sepet_ciz(ImageDraw.Draw(fr, 'RGBA'), cx, cy, sc, A_, g, tl)
    return Dyn(fn)


def kayik_dyn(x0=-160, x1=300, y=1390, t_move=0.0, move_dur=2.0, s=1.0, t0=0.0):
    """Kürek çeken yüzsüz kayıkçı ve önde meyve sepeti; kayık x0'dan x1'e süzülür.
    Deniz çizimi (ör. kizkulesi_dyn) üstüne konur."""
    def fn(fr, tl, dur):
        a = _a(tl, dur, t0)
        if a <= 0:
            return
        A_ = int(255 * a)
        p = eo3(clamp((tl - t_move) / move_dur)) if tl > t_move else 0.0
        x = x0 + (x1 - x0) * p
        yy = y + 4 * math.sin(tl * 3)
        d = ImageDraw.Draw(fr, 'RGBA')
        # iz
        for k in range(3):
            d.line([(x - 150 * s - k * 50 * s, yy + 24 * s + k * 6), (x - 120 * s - k * 50 * s, yy + 24 * s + k * 6)],
                   fill=(190, 220, 245, int(A_ * 0.5 * (1 - k * 0.3) * min(1.0, p * 3))), width=4)
        kisi(d, x - 40 * s, yy + 10 * s, 0.62 * s, (70, 90, 120), A_, kol=0.3)
        sepet_ciz(d, x + 62 * s, yy - 26 * s, 0.32 * s, A_)
        # kürek
        ang = math.sin(tl * 4) * 0.5
        hx, hy = x - 40 * s, yy - 70 * s
        d.line([(hx, hy), (hx - 150 * s * math.cos(0.9 + ang), hy + 150 * s * math.sin(0.9 + ang))], fill=(120, 84, 48, A_),
               width=max(3, int(7 * s)))
        # gövde
        d.polygon([(x - 130 * s, yy - 14 * s), (x + 130 * s, yy - 14 * s), (x + 96 * s, yy + 30 * s), (x - 96 * s, yy + 30 * s)],
                  fill=(120, 70, 40, A_))
        d.line([(x - 130 * s, yy - 14 * s), (x + 130 * s, yy - 14 * s)], fill=(180, 120, 70, A_), width=max(3, int(8 * s)))
    return Dyn(fn)


# ------------------------------------------------------------ Yedi Uyurlar: mağara, uyuyan gençler, Kıtmir, sikke, fırın
GENC_RENK = [(150, 90, 50), (70, 96, 150), (120, 70, 120), (60, 120, 90), (170, 120, 60), (110, 60, 60), (80, 80, 110)]


def yatan(d, x, y, s, govde, A_, sac=(60, 40, 28)):
    """Yan yatmış, yüzsüz uyuyan genç; başı solda. (x, y): bel hizası, y yer çizgisi.
    Çizim x-140*s ile x+190*s, y-70*s ile y arasında."""
    d.rounded_rectangle((x + 40 * s, y - 40 * s, x + 175 * s, y), radius=int(18 * s), fill=(50, 40, 34, A_))
    d.ellipse((x + 160 * s, y - 34 * s, x + 192 * s, y), fill=(40, 30, 26, A_))
    d.rounded_rectangle((x - 90 * s, y - 66 * s, x + 80 * s, y), radius=int(28 * s), fill=govde + (A_,))
    koyu = tuple(max(0, c - 40) for c in govde)
    d.line([(x - 50 * s, y - 44 * s), (x + 10 * s, y - 24 * s)], fill=koyu + (A_,), width=max(3, int(12 * s)))
    hx, hy, hr = x - 112 * s, y - 36 * s, 28 * s
    d.ellipse((hx - hr, hy - hr, hx + hr, hy + hr), fill=TEN + (A_,))
    d.pieslice((hx - hr - 2, hy - hr - 3, hx + hr + 2, hy + hr), 150, 300, fill=sac + (A_,))


def kopek(d, x, y, s, A_, yon=-1, duran=False, faz=0.0, renk=(178, 128, 74)):
    """Kıtmir: yüzsüz değil ama sade bir köpek. yon=-1 başı solda. duran=False: ön ayaklarını uzatıp yatar.
    (x, y): gövde ortası, y yer çizgisi. Çizim yaklaşık x±170*s, y-150*s ile y arasında."""
    def X(dx):
        return x + yon * -dx  # yon=-1 iken +dx sağa

    def box(x0, y0, x1, y1):
        a, b = X(x0), X(x1)
        return (min(a, b), y0, max(a, b), y1)
    koyu = tuple(max(0, c - 50) for c in renk)
    if duran:
        for dx in (-60, -35, 45, 70):
            d.rounded_rectangle(box(dx * s - 9 * s, y - 70 * s, dx * s + 9 * s, y), radius=int(6 * s), fill=koyu + (A_,))
        d.ellipse(box(-95 * s, y - 112 * s, 95 * s, y - 52 * s), fill=renk + (A_,))
        hx, hy = X(-110 * s), y - 120 * s
    else:
        d.ellipse(box(-80 * s, y - 62 * s, 80 * s, y), fill=renk + (A_,))
        d.ellipse(box(30 * s, y - 46 * s, 96 * s, y), fill=koyu + (A_,))
        d.rounded_rectangle(box(-165 * s, y - 20 * s, -50 * s, y), radius=int(9 * s), fill=renk + (A_,))
        d.ellipse(box(-175 * s, y - 20 * s, -145 * s, y), fill=koyu + (A_,))
        hx, hy = X(-105 * s), y - 76 * s
    hr = 34 * s
    d.ellipse((hx - hr, hy - hr, hx + hr, hy + hr), fill=renk + (A_,))
    sx = X(-105 * s - 34 * s)
    d.ellipse((min(sx, X(-105 * s - 74 * s)), hy - 6 * s, max(sx, X(-105 * s - 74 * s)), hy + 24 * s), fill=renk + (A_,))
    nx = X(-105 * s - 74 * s)
    d.ellipse((nx - 9 * s, hy - 2 * s, nx + 9 * s, hy + 14 * s), fill=(30, 22, 20, A_))
    ex = X(-105 * s - 12 * s)
    d.ellipse((ex - 5 * s, hy - 12 * s, ex + 5 * s, hy - 2 * s), fill=(20, 16, 14, A_))
    d.polygon([(X(-105 * s + 6 * s), hy - 24 * s), (X(-105 * s + 34 * s), hy - 10 * s), (X(-105 * s + 22 * s), hy + 34 * s)],
              fill=koyu + (A_,))
    sw = 16 * s * math.sin(faz * 7)
    d.line([(X(78 * s), y - (90 if duran else 40) * s), (X(120 * s), y - (130 if duran else 80) * s + sw)], fill=renk + (A_,),
           width=max(3, int(12 * s)))


def _z_harfleri(fr, tl, noktalar, A_, boy=46):
    f = font(ANTON, boy)
    for k, (zx, zy) in enumerate(noktalar):
        ph = (tl * 0.55 + k * 0.37) % 1
        a = int(A_ * min(1.0, ph * 4) * (1 - ph))
        atext(fr, (zx + ph * 40, zy - ph * 110), 'z', f, (230, 225, 255, a))


def magara_dyn(t0=0.0, cy=1110, t_gencler=None, t_uyku=None, t_kopek=None, t_sarmasik=None, sarmasik_sure=2.0,
               t_gunler=None, t_uyan=None, ac='#B9A7FF'):
    """Dağ yamacında kemerli mağara ağzı; içeride yedi genç yatar, girişte Kıtmir bekler.
    t_gencler: gençler belirir. t_uyku: 'z' harfleri. t_kopek: Kıtmir belirir. t_sarmasik: girişe sarmaşık sarkar
    ('tam' = hazır). t_gunler: gökte güneş/ay döner (zaman geçer). t_uyan: gençler doğrulup ayağa kalkar.
    Çizim cy-470 (dağ tepesi) ile 1480 arasında; t_gunler varsa gök yayı cy-640'a kadar çıkar."""
    col = hexc(ac)
    rng = random.Random(21)
    taslar = [(rng.uniform(0, W), rng.uniform(cy - 380, 1460), rng.uniform(14, 40)) for _ in range(36)]
    sira = [(420, 32, 0.54), (660, 32, 0.54), (390, 98, 0.64), (680, 98, 0.64), (265, 170, 0.74), (520, 170, 0.74), (775, 170, 0.74)]
    yapraklar = [(rng.uniform(170, 910), rng.uniform(0.35, 1.0), rng.uniform(0, 6.28)) for _ in range(16)]
    cx, ey, rx, ry = 540, cy - 60, 380, 280

    def fn(fr, tl, dur):
        a = _a(tl, dur, t0)
        if a <= 0:
            return
        A_ = int(255 * a)
        d = ImageDraw.Draw(fr, 'RGBA')
        if t_gunler is not None and tl > t_gunler:
            u = tl - t_gunler
            for k in range(2):
                q = ((u * 0.9) + k * 0.5) % 1.0
                gx = 120 + 840 * q
                gy = cy - 470 - 170 * math.sin(math.pi * q)
                gun = k == 0
                r = 42 if gun else 34
                comp(fr, with_alpha(blob('#FFE39A' if gun else '#CFD8FF', 220, 0.8), a * 0.8), gx - 110, gy - 110)
                d = ImageDraw.Draw(fr, 'RGBA')
                d.ellipse((gx - r, gy - r, gx + r, gy + r), fill=((255, 214, 90) if gun else (236, 236, 250)) + (A_,))
        # dağ kütlesi
        dag = [(0, 1480), (0, cy - 330), (150, cy - 400), (330, cy - 440), (540, cy - 470), (760, cy - 430), (930, cy - 380),
               (1080, cy - 320), (1080, 1480)]
        d.polygon(dag, fill=(74, 60, 72, A_))
        for (tx, ty, tr) in taslar:
            d.ellipse((tx - tr, ty - tr * 0.6, tx + tr, ty + tr * 0.6), fill=(88, 72, 86, A_))
        d.line(dag[1:-1], fill=(110, 92, 108, A_), width=6)
        # mağara ağzı (kemer)
        pts = [(cx + rx * math.cos(math.radians(t)), ey + ry * math.sin(math.radians(t))) for t in range(180, 361, 6)]
        pts += [(cx + rx, cy + 175), (cx - rx, cy + 175)]
        d.polygon(pts, fill=(16, 12, 22, A_))
        d.line(pts[:-2], fill=(54, 42, 56, A_), width=16)
        # iç zemin ve hafif ışık
        d.polygon([(cx - rx + 30, cy + 175), (cx + rx - 30, cy + 175), (cx + rx - 70, cy + 20), (cx - rx + 70, cy + 20)],
                  fill=(40, 32, 46, A_))
        comp(fr, with_alpha(blob(ac, 700, 0.35), a), cx - 350, cy - 300)
        d = ImageDraw.Draw(fr, 'RGBA')
        # ön zemin (giriş önü)
        d.rectangle((0, cy + 175, W, 1480), fill=(62, 50, 62, A_))
        d.line([(0, cy + 175), (W, cy + 175)], fill=(96, 80, 96, A_), width=6)
        # gençler
        if t_gencler is not None and tl > t_gencler:
            u = tl - t_gencler
            ag = int(255 * clamp(u / 0.4) * a)
            uyan = 0.0 if t_uyan is None else clamp((tl - t_uyan) / 0.5)
            for i, (gx, gy, gs) in enumerate(sira):
                if uyan > 0 and i >= 4:
                    kisi(d, gx, cy + gy + 4, gs * 1.25 * (0.8 + 0.2 * eback(uyan)), GENC_RENK[i], int(ag * uyan),
                         kol=0.25 + 0.5 * uyan)
                    if uyan < 1:
                        yatan(d, gx, cy + gy, gs, GENC_RENK[i], int(ag * (1 - uyan)))
                elif uyan > 0:
                    # arka sıradakiler doğrulup oturur
                    kisi(d, gx, cy + gy + 4, gs * 0.9, GENC_RENK[i], int(ag * uyan), kol=0.2)
                    if uyan < 1:
                        yatan(d, gx, cy + gy, gs, GENC_RENK[i], int(ag * (1 - uyan)))
                else:
                    yatan(d, gx, cy + gy, gs, GENC_RENK[i], ag)
            if t_uyku is not None and tl > t_uyku and uyan < 0.5:
                az = int(ag * clamp((tl - t_uyku) / 0.4) * (1 - 2 * uyan))
                _z_harfleri(fr, tl, [(gx - 125 * gs, cy + gy - 95 * gs) for (gx, gy, gs) in sira[::2]], az, boy=56)
                d = ImageDraw.Draw(fr, 'RGBA')
        # sarmaşık
        if t_sarmasik is not None:
            p = 1.0 if t_sarmasik == 'tam' else eo3(clamp((tl - t_sarmasik) / sarmasik_sure))
            if p > 0:
                for (sx, ln, ph) in yapraklar:
                    ust = ey - ry * math.sqrt(max(0.0, 1 - ((sx - cx) / rx) ** 2))
                    boy = ln * 300 * p
                    sw = 6 * math.sin(tl * 1.3 + ph)
                    d.line([(sx, ust), (sx + sw, ust + boy)], fill=(56, 120, 64, A_), width=5)
                    for k in range(int(boy // 34)):
                        lx, ly = sx + sw * (k * 34 / max(1, boy)), ust + 20 + k * 34
                        sg = 1 if k % 2 else -1
                        d.ellipse((lx + sg * 4 - 13, ly - 8, lx + sg * 4 + 13, ly + 8), fill=(78, 158, 84, A_))
        # Kıtmir girişte
        if t_kopek is not None and tl > t_kopek:
            u = tl - t_kopek
            ak = int(255 * clamp(u / 0.35) * a)
            kopek(d, 850, cy + 268, 0.85 * (0.85 + 0.15 * eback(u / 0.45)), ak, yon=-1, faz=tl)
    return Dyn(fn)


def kacis_dyn(t0=0.0, cy=1250, t_yuru=0.0, yuru_sure=3.2, t_kopek=None, n=7):
    """Ay ışığında şehir surlarından kaçan yedi genç; sağda mağaralı dağ. t_kopek: Kıtmir peşlerinden gelir.
    Çizim cy-620 (ay) ile 1480 arasında."""
    def fn(fr, tl, dur):
        a = _a(tl, dur, t0)
        if a <= 0:
            return
        A_ = int(255 * a)
        comp(fr, with_alpha(blob('#DDE4FF', 300, 0.7), a), 860 - 150, cy - 560 - 150)
        d = ImageDraw.Draw(fr, 'RGBA')
        d.ellipse((860 - 56, cy - 616, 860 + 56, cy - 504), fill=(240, 240, 252, A_))
        d.ellipse((860 - 22, cy - 600, 860 + 70, cy - 516), fill=(0, 0, 0, 0))
        # uzak tepeler
        d.polygon([(0, cy), (0, cy - 140), (200, cy - 200), (420, cy - 150), (640, cy - 210), (820, cy - 170), (1080, cy - 230),
                   (1080, cy)], fill=(40, 30, 60, A_))
        # şehir surları (solda)
        d.rectangle((0, cy - 260, 230, cy), fill=(96, 82, 104, A_))
        for k in range(6):
            d.rectangle((k * 40, cy - 290, k * 40 + 24, cy - 260), fill=(96, 82, 104, A_))
        d.rectangle((150, cy - 340, 230, cy - 260), fill=(110, 94, 118, A_))
        d.pieslice((60, cy - 150, 150, cy - 60), 180, 360, fill=(30, 22, 40, A_))
        d.rectangle((60, cy - 105, 150, cy), fill=(30, 22, 40, A_))
        # sağda mağaralı dağ
        d.polygon([(760, cy), (900, cy - 300), (1000, cy - 360), (1080, cy - 330), (1080, cy)], fill=(70, 56, 72, A_))
        d.pieslice((930, cy - 150, 1050, cy - 30), 180, 360, fill=(16, 12, 22, A_))
        d.rectangle((930, cy - 90, 1050, cy), fill=(16, 12, 22, A_))
        # yol / zemin
        d.rectangle((0, cy, W, 1480), fill=(50, 40, 60, A_))
        p = eo3(clamp((tl - t_yuru) / yuru_sure)) if tl > t_yuru else 0.0
        for i in range(n):
            x = 250 + i * 68 + 170 * p
            bob = 6 * abs(math.sin(tl * 7 + i))
            kisi(d, x, cy + 70 - bob, 0.82, GENC_RENK[i % len(GENC_RENK)], A_, kol=0.15)
        if t_kopek is not None and tl > t_kopek:
            u = tl - t_kopek
            ak = int(255 * clamp(u / 0.3) * a)
            kx = 120 + 190 * eo3(clamp(u / 1.2)) + 170 * p * 0.4
            kopek(d, kx, cy + 75 - 4 * abs(math.sin(tl * 9)), 0.62, ak, yon=1, duran=True, faz=tl * 2)
    return Dyn(fn)


def heykel(d, x, base, s, A_):
    """Taş put (yüzsüz, gri) ve kaidesi. Çizim base-470*s ile base arasında."""
    tas, koyu = (168, 168, 178, A_), (132, 132, 144, A_)
    d.rectangle((x - 90 * s, base - 150 * s, x + 90 * s, base), fill=koyu)
    d.rectangle((x - 105 * s, base - 165 * s, x + 105 * s, base - 145 * s), fill=tas)
    b = base - 165 * s
    d.polygon([(x - 40 * s, b), (x + 40 * s, b), (x + 30 * s, b - 200 * s), (x - 30 * s, b - 200 * s)], fill=tas)
    for sg in (-1, 1):
        d.line([(x + sg * 30 * s, b - 185 * s), (x + sg * 75 * s, b - 250 * s)], fill=tas, width=max(4, int(18 * s)))
    d.ellipse((x - 32 * s, b - 268 * s, x + 32 * s, b - 204 * s), fill=tas)
    d.polygon([(x - 30 * s, b - 250 * s), (x, b - 305 * s), (x + 30 * s, b - 250 * s)], fill=koyu)


def put_dyn(t0=0.0, base=1320, t_kral=None, t_gencler=None, t_hayir=None, ac='#B9A7FF'):
    """Sütunlu meydan: ortada taş put, solda emreden kral, sağda karşı çıkan gençler (kollar aşağıda).
    t_hayir: gençlerin üstünde kırmızı çarpı. Çizim base-560 ile base+150 arasında."""
    def fn(fr, tl, dur):
        a = _a(tl, dur, t0)
        if a <= 0:
            return
        A_ = int(255 * a)
        d = ImageDraw.Draw(fr, 'RGBA')
        d.rectangle((0, base, W, base + 150), fill=(70, 56, 70, A_))
        for x in (90, 990):
            d.rectangle((x - 26, base - 520, x + 26, base), fill=(196, 182, 160, A_))
            d.rectangle((x - 40, base - 540, x + 40, base - 516), fill=(210, 196, 172, A_))
        d.rectangle((40, base - 560, 1040, base - 538), fill=(210, 196, 172, A_))
        comp(fr, with_alpha(blob(ac, 520, 0.4), a), 540 - 260, base - 520)
        d = ImageDraw.Draw(fr, 'RGBA')
        heykel(d, 540, base, 1.15, A_)
        if t_kral is not None and tl > t_kral:
            u = tl - t_kral
            kisi(d, 230, base + 60, 1.45 * (0.85 + 0.15 * eback(u / 0.4)), (120, 36, 60),
                 int(255 * clamp(u / 0.3) * a), tip='kral', kol=0.9)
        if t_gencler is not None and tl > t_gencler:
            for i, x in enumerate((780, 870, 960)):
                u = tl - t_gencler - i * 0.12
                if u <= 0:
                    continue
                kisi(d, x, base + 60, 1.05 * (0.85 + 0.15 * eback(u / 0.4)), GENC_RENK[i],
                     int(255 * clamp(u / 0.3) * a), kol=0.0)
        if t_hayir is not None and tl > t_hayir:
            u = tl - t_hayir
            ah = int(255 * clamp(u / 0.25) * a)
            sc = 0.6 + 0.4 * eback(u / 0.4)
            hx, hy, r = 870, base - 330, 60 * sc
            d.line([(hx - r, hy - r), (hx + r, hy + r)], fill=(235, 70, 70, ah), width=int(22 * sc))
            d.line([(hx - r, hy + r), (hx + r, hy - r)], fill=(235, 70, 70, ah), width=int(22 * sc))
    return Dyn(fn)


def sikke_ciz(d, cx, cy, R, A_, sx=1.0):
    """Eski gümüş para: tırtıklı kenar, ortada taç, çevresinde nokta dizisi, yer yer kararmış."""
    d.ellipse((cx - R * sx, cy - R, cx + R * sx, cy + R), fill=(150, 152, 160, A_))
    r1, r2, r3 = R * 0.94, R * 0.8, R * 0.87
    d.ellipse((cx - r1 * sx, cy - r1, cx + r1 * sx, cy + r1), fill=(196, 198, 206, A_))
    d.ellipse((cx - r2 * sx, cy - r2, cx + r2 * sx, cy + r2), outline=(150, 152, 160, A_), width=max(2, int(R * 0.03)))
    for k in range(28):
        t = k / 28 * 2 * math.pi
        px, py = cx + r3 * sx * math.cos(t), cy + r3 * math.sin(t)
        r = R * 0.025
        d.ellipse((px - r * sx, py - r, px + r * sx, py + r), fill=(128, 130, 140, A_))
    if sx > 0.5:
        k = R * 0.42 * sx
        y0 = cy + R * 0.18
        d.polygon([(cx - k, y0), (cx - k, cy - R * 0.25), (cx - k * 0.5, cy), (cx, cy - R * 0.38), (cx + k * 0.5, cy),
                   (cx + k, cy - R * 0.25), (cx + k, y0)], fill=(140, 142, 152, A_))
        d.rectangle((cx - k, y0, cx + k, y0 + R * 0.12), fill=(140, 142, 152, A_))
        for (px, py, r) in ((-0.45, 0.4, 0.12), (0.35, -0.5, 0.09), (0.55, 0.3, 0.07)):
            d.ellipse((cx + px * R * sx - r * R * sx, cy + py * R - r * R, cx + px * R * sx + r * R * sx, cy + py * R + r * R),
                      fill=(110, 118, 108, int(A_ * 0.55)))


def sikke_dyn(cx=540, cy=800, R=170, t0=0.0, yan=()):
    """Dönerek beliren eski gümüş para; yan: [(x, y, R, t)] küçük paralar."""
    def fn(fr, tl, dur):
        u = tl - t0
        if u <= 0:
            return
        a = clamp(u / 0.25) * out_alpha(tl, dur)
        A_ = int(255 * a)
        comp(fr, with_alpha(blob('#E6ECFF', int(R * 3), 0.45), a), cx - R * 1.5, cy - R * 1.5)
        d = ImageDraw.Draw(fr, 'RGBA')
        spin = abs(math.cos(min(1.0, u / 0.9) * math.pi * 2)) if u < 0.9 else 1.0
        sikke_ciz(d, cx, cy, R, A_, max(0.08, spin))
        for (x, y, r, t) in yan:
            if tl > t0 + t:
                ak = int(255 * clamp((tl - t0 - t) / 0.25) * out_alpha(tl, dur))
                sikke_ciz(d, x, y, r, ak)
    return Dyn(fn)


def firin_dyn(t0=0.0, base=1320, t_yemliha=0.0, t_para=None, t_soru=None, ac='#B9A7FF'):
    """Taş fırın ve tezgâh: arkada fırıncı (beyaz külah), solda Yemliha. t_para: Yemliha'nın elinde eski para parlar.
    t_soru: fırıncının üstünde '?' belirir. Çizim base-520 ile base+150 arasında."""
    col = hexc(ac)

    def fn(fr, tl, dur):
        a = _a(tl, dur, t0)
        if a <= 0:
            return
        A_ = int(255 * a)
        d = ImageDraw.Draw(fr, 'RGBA')
        d.rectangle((0, base, W, base + 150), fill=(92, 70, 56, A_))
        # taş fırın (sağda)
        d.pieslice((600, base - 470, 1040, base - 30), 180, 360, fill=(170, 120, 92, A_))
        d.rectangle((600, base - 250, 1040, base), fill=(170, 120, 92, A_))
        for k in range(5):
            d.arc((600 + 10, base - 470 + 10 + k * 4, 1040 - 10, base - 30 - k * 4), 200, 340, fill=(150, 102, 78, A_), width=3)
        d.pieslice((730, base - 250, 910, base - 70), 180, 360, fill=(36, 20, 16, A_))
        d.rectangle((730, base - 160, 910, base - 40), fill=(36, 20, 16, A_))
        g = 0.7 + 0.3 * math.sin(tl * 9)
        comp(fr, with_alpha(blob('#FF9A3C', 260, 0.9), a * g), 820 - 130, base - 130 - 130)
        d = ImageDraw.Draw(fr, 'RGBA')
        for k in range(5):
            fx = 760 + k * 30
            fh = 50 + 22 * math.sin(tl * 10 + k)
            d.polygon([(fx - 18, base - 40), (fx + 18, base - 40), (fx, base - 40 - fh)], fill=(255, 150 - k * 10, 40, A_))
        # fırıncı (tezgâhın arkasında)
        kisi(d, 450, base - 20, 1.45, (226, 222, 214), A_, tip='vezir', kol=0.35)
        # tezgâh ve ekmekler
        d.rectangle((250, base - 170, 640, base - 128), fill=(140, 96, 60, A_))
        d.rectangle((262, base - 128, 628, base), fill=(116, 78, 50, A_))
        for k in range(4):
            bx = 300 + k * 88
            d.ellipse((bx - 38, base - 214, bx + 38, base - 166), fill=(214, 156, 80, A_))
            d.arc((bx - 24, base - 208, bx + 24, base - 176), 200, 340, fill=(240, 196, 120, A_), width=4)
        # Yemliha
        if tl > t_yemliha:
            u = tl - t_yemliha
            ay = int(255 * clamp(u / 0.3) * a)
            kisi(d, 150, base + 60, 1.3 * (0.85 + 0.15 * eback(u / 0.4)), GENC_RENK[1], ay, kol=0.55)
            if t_para is not None and tl > t_para:
                v = tl - t_para
                ap = int(255 * clamp(v / 0.25) * a)
                px, py = 150 + 46 * 1.3 + 20 * 1.3, base + 60 - 210 * 1.3 + 70 * 1.3 - 10
                comp(fr, with_alpha(blob('#E6ECFF', 160, 0.8), ap / 255 * (0.7 + 0.3 * math.sin(tl * 6))), px - 80, py - 80)
                d = ImageDraw.Draw(fr, 'RGBA')
                sikke_ciz(d, px, py, 30 * (0.7 + 0.3 * eback(v / 0.4)), ap)
        if t_soru is not None and tl > t_soru:
            u = tl - t_soru
            aq = clamp(u / 0.3) * a
            sq = 0.6 + 0.4 * eback(u / 0.45)
            fq = font(ANTON, int(170 * sq))
            qx, qy = 450, base - 500
            comp(fr, with_alpha(blob(ac, 280, 0.6), aq * (0.7 + 0.3 * math.sin(tl * 4))), qx - 140, qy - 140)
            atext(fr, (qx - fq.getlength('?') / 2, qy - 110 * sq), '?', fq, (col[0], col[1], col[2], int(255 * aq)))
    return Dyn(fn)


# ------------------------------------------------------------ Erciyes ile Ali Dağı: karlı dağ, ejderha, oba, bey, yiğit, gelinlik
def ejderha(d, x, y, s, A_, faz=0.0, renk=(70, 150, 96), yon=-1):
    """Sembolik, sevimli-ürkütücü ejderha silueti (yüzsüz, kanatlı, kıvrık kuyruklu).
    (x, y): gövdenin alt ortası. yon=-1: başı solda. Çizim x±190*s, y-230*s ile y arasında."""
    def X(dx):
        return x + yon * -dx
    koyu = tuple(max(0, c - 45) for c in renk)
    # kuyruk (S kıvrımı)
    pts = []
    for k in range(18):
        q = k / 17
        pts.append((X(60 * s + q * 130 * s), y - 30 * s - math.sin(q * 3.2 + faz) * 34 * s - q * 30 * s))
    for k, (px, py) in enumerate(pts):
        r = (20 - 14 * k / 18) * s
        d.ellipse((px - r, py - r, px + r, py + r), fill=renk + (A_,))
    tx, ty = pts[-1]
    d.polygon([(tx, ty - 14 * s), (X(205 * s), ty - 4 * s), (tx, ty + 12 * s)], fill=koyu + (A_,))
    # kanat (arkada)
    kan = 0.5 + 0.5 * math.sin(faz * 1.6)
    ky = y - 120 * s - 40 * s * kan
    d.polygon([(X(-10 * s), y - 80 * s), (X(30 * s), ky - 70 * s), (X(90 * s), ky - 20 * s), (X(130 * s), ky + 10 * s),
               (X(70 * s), y - 70 * s)], fill=koyu + (A_,))
    # gövde
    d.ellipse((min(X(-70 * s), X(90 * s)), y - 100 * s, max(X(-70 * s), X(90 * s)), y - 10 * s), fill=renk + (A_,))
    for dx in (-40, 50):
        d.rounded_rectangle((min(X(dx * s - 12 * s), X(dx * s + 12 * s)), y - 40 * s, max(X(dx * s - 12 * s), X(dx * s + 12 * s)), y),
                            radius=int(6 * s), fill=koyu + (A_,))
    # sırt dikenleri
    for k in range(5):
        bx = X(-40 * s + k * 28 * s)
        by = y - 100 * s + abs(k - 2) * 6 * s
        d.polygon([(bx - 10 * s, by + 6 * s), (bx, by - 22 * s), (bx + 10 * s, by + 6 * s)], fill=(226, 190, 80, A_))
    # boyun + baş
    nx, ny = X(-95 * s), y - 150 * s
    d.line([(X(-50 * s), y - 70 * s), (nx, ny)], fill=renk + (A_,), width=max(4, int(34 * s)))
    hr = 30 * s
    d.ellipse((nx - hr, ny - hr * 0.8, nx + hr, ny + hr * 0.8), fill=renk + (A_,))
    mx = X(-135 * s)
    d.polygon([(nx, ny - hr * 0.6), (mx, ny - 6 * s), (mx, ny + 14 * s), (nx, ny + hr * 0.7)], fill=renk + (A_,))
    for dx in (-80, -100):
        d.polygon([(X(dx * s), ny - hr * 0.6), (X((dx + 14) * s), ny - hr * 1.7), (X((dx + 22) * s), ny - hr * 0.5)],
                  fill=(226, 190, 80, A_))
    ex = X(-108 * s)
    d.ellipse((ex - 5 * s, ny - 10 * s, ex + 5 * s, ny), fill=(255, 220, 90, A_))
    return mx, ny + 4 * s  # ağız noktası


def _alev_dili(d, x0, y0, x1, y1, w, A_, tl):
    """(x0,y0)'dan (x1,y1)'e uzanan dalgalı alev dili (dış turuncu, iç sarı)."""
    for kat, (renk, oran) in enumerate([((255, 110, 30), 1.0), ((255, 190, 60), 0.62), ((255, 245, 200), 0.3)]):
        pts_ust, pts_alt = [], []
        for k in range(14):
            q = k / 13
            cx = x0 + (x1 - x0) * q
            cy = y0 + (y1 - y0) * q + math.sin(q * 9 - tl * 14 + kat) * 8 * q
            ww = w * oran * (0.25 + 0.75 * math.sin(q * math.pi * 0.9 + 0.15)) * (0.85 + 0.15 * math.sin(tl * 17 + k))
            pts_ust.append((cx, cy - ww))
            pts_alt.append((cx, cy + ww))
        d.polygon(pts_ust + pts_alt[::-1], fill=renk + (int(A_ * (0.95 if kat else 0.85)),))


def erciyes_dyn(t0=0.0, cy=1300, peak=700, t_ejder=None, t_ates=None, ac='#FF9A62', s_ejder=0.85):
    """Erciyes: geniş tabanlı, karlı, iki zirveli volkanik dağ. t_ejder: zirvede ejderha belirir;
    t_ates: ejderha göğe doğru alev püskürtür (kimseye değil). Çizim peak-240 ile cy+170 arasında."""
    L = [(540, peak), (470, peak + 40), (380, peak + 150), (250, peak + 330), (90, peak + 500), (0, peak + 560)]
    R = [(540, peak), (610, peak + 60), (660, peak + 50), (720, peak + 130), (860, peak + 330), (1000, peak + 480), (1080, peak + 520)]
    rng = random.Random(21)
    kar_dil = [(rng.uniform(-1, 1), rng.uniform(0.6, 1.0)) for _ in range(9)]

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
        # arkadaki uzak dağlar
        d.polygon([(0, cy), (0, peak + 430), (160, peak + 380), (300, peak + 450), (0, cy)], fill=(52, 44, 70, A_))
        d.polygon([(760, cy), (940, peak + 400), (1080, peak + 360), (1080, cy)], fill=(52, 44, 70, A_))
        # ana dağ
        d.polygon([(0, cy)] + L[::-1] + R[1:] + [(1080, cy)], fill=(88, 76, 104, A_))
        d.polygon([(540, peak), (610, peak + 60), (720, peak + 130), (860, peak + 330), (700, peak + 260), (600, peak + 120)],
                  fill=(70, 60, 86, A_))
        # kar örtüsü (dilli alt kenar)
        ys = peak + 250
        xl, xr = edge(L, ys), edge(R, ys)
        pts = [(x, y) for (x, y) in R if y < ys] + [(xr, ys)]
        n = len(kar_dil)
        for k, (jit, uz) in enumerate(kar_dil):
            x = xr - (xr - xl) * (k + 0.5) / n
            pts.append((x + jit * 8, ys + (70 * uz if k % 2 else -10)))
        pts += [(xl, ys)] + [(x, y) for (x, y) in L[::-1] if y < ys]
        d.polygon(pts, fill=(238, 243, 255, A_))
        d.polygon([(540, peak), (610, peak + 60), (660, peak + 50), (700, peak + 110), (610, peak + 130), (560, peak + 70)],
                  fill=(206, 216, 238, A_))
        # ön tepeler
        d.polygon([(0, cy), (0, cy - 90), (240, cy - 140), (520, cy - 100), (780, cy - 150), (1080, cy - 110), (1080, cy)],
                  fill=(44, 36, 58, A_))
        d.rectangle((0, cy, W, cy + 170), fill=(36, 30, 48, A_))
        if t_ejder is not None and tl > t_ejder:
            u = tl - t_ejder
            ae = int(255 * clamp(u / 0.35) * out_alpha(tl, dur))
            sc = s_ejder * (0.8 + 0.2 * eback(clamp(u / 0.5)))
            ex, ey = 600, peak + 30 - 6 * math.sin(tl * 2.2)
            if t_ates is not None and tl > t_ates:
                g = clamp((tl - t_ates) / 0.3) * a
                comp(fr, with_alpha(blob(ac, 560, 0.55), g * (0.8 + 0.2 * math.sin(tl * 9))), ex - 380, ey - 420)
            mx, my = ejderha(d, ex, ey, sc, ae, faz=tl * 2.5)
            if t_ates is not None and tl > t_ates:
                ua = clamp((tl - t_ates) / 0.4)
                uz = 230 * sc * ua
                _alev_dili(d, mx, my, mx - uz * 0.9, my - uz * 0.38, 30 * sc, int(ae * ua), tl)
    return Dyn(fn)


def yurt(d, x, base, w, A_, renk=(214, 196, 160), kapi=(150, 60, 50)):
    """Topak ev (Türkmen çadırı): yuvarlak kubbe, desenli şerit, kapı. Çizim base-0.95*w ile base arasında."""
    h = 0.55 * w
    d.rectangle((x - w / 2, base - h, x + w / 2, base), fill=renk + (A_,))
    d.pieslice((x - w / 2, base - h - 0.42 * w, x + w / 2, base - h + 0.42 * w), 180, 360, fill=renk + (A_,))
    koyu = tuple(max(0, c - 40) for c in renk)
    d.rectangle((x - w / 2, base - h * 0.62, x + w / 2, base - h * 0.5), fill=(170, 60, 56, A_))
    for k in range(6):
        px = x - w / 2 + (k + 0.5) * w / 6
        d.polygon([(px - w * 0.03, base - h * 0.56), (px, base - h * 0.62), (px + w * 0.03, base - h * 0.56), (px, base - h * 0.5)],
                  fill=(240, 200, 90, A_))
    d.rounded_rectangle((x - w * 0.11, base - h * 0.45, x + w * 0.11, base), radius=int(w * 0.05), fill=kapi + (A_,))
    d.ellipse((x - w * 0.09, base - h - 0.45 * w, x + w * 0.09, base - h - 0.37 * w), fill=koyu + (A_,))


def oba_dyn(t0=0.0, base=1330, uzak_dag=True):
    """Ercişler obası: arkada karlı dağ silueti, önde üç topak ev ve çimen. Çizim base-560 ile base+150 arasında."""
    def fn(fr, tl, dur):
        a = _a(tl, dur, t0)
        if a <= 0:
            return
        A_ = int(255 * a)
        d = ImageDraw.Draw(fr, 'RGBA')
        if uzak_dag:
            d.polygon([(380, base - 160), (700, base - 560), (760, base - 540), (1080, base - 250), (1080, base - 160)],
                      fill=(72, 64, 92, A_))
            d.polygon([(640, base - 485), (700, base - 560), (760, base - 540), (812, base - 488), (770, base - 470),
                       (730, base - 492), (690, base - 466)], fill=(232, 238, 252, A_))
        d.polygon([(0, base - 120), (300, base - 170), (640, base - 140), (1080, base - 190), (1080, base + 150), (0, base + 150)],
                  fill=(62, 92, 62, A_))
        d.rectangle((0, base, W, base + 150), fill=(54, 80, 54, A_))
        yurt(d, 170, base - 40, 230, A_)
        yurt(d, 900, base - 60, 200, A_, renk=(200, 180, 146))
        yurt(d, 540, base - 90, 170, A_, renk=(190, 172, 140), kapi=(120, 52, 46))
        # duman
        for k in range(4):
            ph = (tl * 0.35 + k * 0.25) % 1
            d.ellipse((540 - 22 + ph * 30, base - 300 - ph * 140, 540 + 22 + ph * 30, base - 260 - ph * 140),
                      fill=(255, 255, 255, int(A_ * 0.25 * (1 - ph))))
    return Dyn(fn)


def bey(d, x, base, s, A_, kaftan=(40, 70, 120)):
    """Yüzsüz oba beyi: uzun kaftan, kuşak, kürk kalpak. Çizim base-300*s ile base arasında."""
    kisi(d, x, base, s, kaftan, A_, tip='yok', kol=0.15)
    d.polygon([(x - 36 * s, base - 70 * s), (x + 36 * s, base - 70 * s), (x + 44 * s, base - 8 * s), (x - 44 * s, base - 8 * s)],
              fill=kaftan + (A_,))
    d.rectangle((x - 30 * s, base - 120 * s, x + 30 * s, base - 108 * s), fill=(220, 170, 60, A_))
    hy = base - 210 * s + 18 * s
    hr = 28 * s
    d.rounded_rectangle((x - hr * 1.05, hy - hr * 2.1, x + hr * 1.05, hy - hr * 0.55), radius=int(10 * s), fill=(96, 70, 50, A_))
    d.rectangle((x - hr * 1.15, hy - hr * 0.8, x + hr * 1.15, hy - hr * 0.45), fill=(130, 100, 70, A_))
    d.ellipse((x - hr * 0.3, hy - hr * 2.3, x + hr * 0.3, hy - hr * 1.8), fill=(230, 60, 60, A_))


def yigit(d, x, base, s, A_, govde=(150, 60, 50), kilic=True, kol=0.1):
    """Yüzsüz yiğit Er: kısa saç, yelek, belinde kılıç."""
    kisi(d, x, base, s, govde, A_, tip='genc', kol=kol)
    d.polygon([(x - 26 * s, base - 160 * s), (x - 6 * s, base - 160 * s), (x - 10 * s, base - 72 * s), (x - 30 * s, base - 72 * s)],
              fill=(60, 40, 30, A_))
    d.polygon([(x + 26 * s, base - 160 * s), (x + 6 * s, base - 160 * s), (x + 10 * s, base - 72 * s), (x + 30 * s, base - 72 * s)],
              fill=(60, 40, 30, A_))
    if kilic:
        d.line([(x + 20 * s, base - 90 * s), (x + 70 * s, base - 10 * s)], fill=(200, 205, 215, A_), width=max(3, int(8 * s)))
        d.line([(x + 12 * s, base - 100 * s), (x + 30 * s, base - 82 * s)], fill=(200, 160, 60, A_), width=max(3, int(10 * s)))


def figur_dyn(x, base, s, t0=0.0, tur='bey', yuru=None, govde=None):
    """Tek figür: tur 'bey', 'yigit' ya da 'cis' (prenses gibi, kırmızı elbiseli).
    yuru=(x_hedef, t_bas, sure): figür x'ten x_hedef'e yürür (adım sallantısıyla)."""
    def fn(fr, tl, dur):
        u = tl - t0
        if u <= 0:
            return
        A_ = int(255 * clamp(u / 0.3) * out_alpha(tl, dur))
        sc = s * (0.88 + 0.12 * eback(clamp(u / 0.4)))
        xx, bob = x, 0.0
        if yuru is not None:
            hx, tb, su = yuru
            p = clamp((tl - tb) / su) if tl > tb else 0.0
            xx = x + (hx - x) * eo3(p)
            if 0 < p < 1:
                bob = 7 * s * abs(math.sin(tl * 8))
        d = ImageDraw.Draw(fr, 'RGBA')
        if tur == 'bey':
            bey(d, xx, base - bob, sc, A_)
        elif tur == 'yigit':
            yigit(d, xx, base - bob, sc, A_, govde=govde or (150, 60, 50))
        else:
            prenses(d, xx, base - bob, sc, A_, elbise=govde or (186, 50, 70))
    return Dyn(fn)


def gelinlik_dyn(cx=540, cy=860, s=1.0, t0=0.0, ac='#FF9A62'):
    """Beyaz gelinlik (askıda, süzülür) ve parıltılar. Çizim cy-260*s ile cy+260*s arasında."""
    rng = random.Random(5)
    par = [(rng.uniform(-1, 1), rng.uniform(-1, 1), rng.uniform(0, 6.28)) for _ in range(9)]

    def fn(fr, tl, dur):
        u = tl - t0
        if u <= 0:
            return
        a = clamp(u / 0.35) * out_alpha(tl, dur)
        A_ = int(255 * a)
        sc = s * (0.8 + 0.2 * eback(clamp(u / 0.5)))
        y = cy - 8 * math.sin(tl * 2.2)
        comp(fr, with_alpha(blob('#FFF4E0', 520, 0.5), a), cx - 260, y - 260)
        d = ImageDraw.Draw(fr, 'RGBA')
        # askı
        d.arc((cx - 26 * sc, y - 262 * sc, cx + 26 * sc, y - 214 * sc), 180, 360, fill=(200, 170, 110, A_), width=max(2, int(6 * sc)))
        d.line([(cx - 70 * sc, y - 200 * sc), (cx, y - 236 * sc), (cx + 70 * sc, y - 200 * sc)], fill=(200, 170, 110, A_),
               width=max(2, int(6 * sc)))
        beyaz, golge = (250, 250, 252, A_), (222, 226, 238, A_)
        # korsaj
        d.polygon([(cx - 62 * sc, y - 200 * sc), (cx + 62 * sc, y - 200 * sc), (cx + 44 * sc, y - 60 * sc), (cx - 44 * sc, y - 60 * sc)],
                  fill=beyaz)
        # etek
        d.polygon([(cx - 44 * sc, y - 60 * sc), (cx + 44 * sc, y - 60 * sc), (cx + 190 * sc, y + 250 * sc), (cx - 190 * sc, y + 250 * sc)],
                  fill=beyaz)
        for k in (-2, -1, 1, 2):
            d.line([(cx + k * 14 * sc, y - 50 * sc), (cx + k * 70 * sc, y + 245 * sc)], fill=golge, width=max(2, int(5 * sc)))
        # kırmızı kuşak (gelin kuşağı)
        d.rectangle((cx - 48 * sc, y - 82 * sc, cx + 48 * sc, y - 56 * sc), fill=(200, 40, 52, A_))
        d.polygon([(cx + 10 * sc, y - 60 * sc), (cx + 40 * sc, y + 30 * sc), (cx + 22 * sc, y + 34 * sc), (cx - 2 * sc, y - 56 * sc)],
                  fill=(200, 40, 52, A_))
        col = hexc(ac)
        for (ux, uy, ph) in par:
            tw = 0.5 + 0.5 * math.sin(tl * 5 + ph)
            x, yy = cx + ux * 230 * sc, y + uy * 230 * sc
            r = (4 + 6 * tw) * sc
            d.line([(x - r * 2, yy), (x + r * 2, yy)], fill=(col[0], col[1], col[2], int(A_ * tw)), width=2)
            d.line([(x, yy - r * 2), (x, yy + r * 2)], fill=(col[0], col[1], col[2], int(A_ * tw)), width=2)
    return Dyn(fn)


# ------------------------------------------------------------ Erciyes ile Ali Dağı 2: gelinlik giyen dağ, zirvede ejderha
_DAG_L = [(540, 0), (470, 40), (380, 150), (250, 330), (90, 500), (0, 560)]
_DAG_R = [(540, 0), (610, 60), (660, 50), (720, 130), (860, 330), (1000, 480), (1080, 520)]


def _dag_x(pts, peak, y):
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        if peak + y0 <= y <= peak + y1:
            return x0 + (x1 - x0) * (y - peak - y0) / max(1e-6, y1 - y0)
    return pts[-1][0]


def gelin_dag_dyn(t0=0.0, cy=1330, peak=800, t_yayil=0.0, sure=1.8, korsaj=True, t_yildiz=None, t_ejder=None,
                  ac='#FF9A62'):
    """Gelinlik giymiş Erciyes: t_yayil'da beyaz etek zirveden yamaçlara yayılır (kar = gelinlik).
    korsaj: zirvede gelinliğin üst kısmı ve kırmızı kuşak. t_yildiz: gökte iki yıldız yan yana parlar (Er ile Cis).
    t_ejder: zirvede küçük ejderha belirir (t_yayil=99 ile karsız, çıplak dağ).
    Çizim peak-190 (yıldızlar peak-330) ile ekranın altı arasında."""
    rng = random.Random(11)
    tane = [(rng.uniform(0, W), rng.uniform(0, 1), rng.uniform(0.5, 1.0), rng.uniform(0, 6.28)) for _ in range(46)]

    def fn(fr, tl, dur):
        a = _a(tl, dur, t0)
        if a <= 0:
            return
        A_ = int(255 * a)
        L = [(x, peak + y) for x, y in _DAG_L]
        R = [(x, peak + y) for x, y in _DAG_R]
        q = eo3(clamp((tl - t_yayil) / sure)) if tl > t_yayil else 0.0
        if q > 0:
            comp(fr, with_alpha(blob('#DCE6FF', 900, 0.45), a * q), 540 - 450, peak - 330)
        d = ImageDraw.Draw(fr, 'RGBA')
        d.polygon([(0, cy), (0, peak + 430), (160, peak + 380), (300, peak + 450), (0, cy)], fill=(52, 44, 70, A_))
        d.polygon([(760, cy), (940, peak + 400), (1080, peak + 360), (1080, cy)], fill=(52, 44, 70, A_))
        d.polygon([(0, cy)] + L[::-1] + R[1:] + [(1080, cy)], fill=(88, 76, 104, A_))
        d.polygon([(540, peak), (610, peak + 60), (720, peak + 130), (860, peak + 330), (700, peak + 260), (600, peak + 120)],
                  fill=(70, 60, 86, A_))
        if q > 0:
            # etek: zirveden aşağı inen beyaz örtü, fistolu (dantel) kenar
            ys = peak + 60 + (min(cy - peak - 215, 400) - 60) * q
            xl, xr = _dag_x(_DAG_L, peak, ys), _dag_x(_DAG_R, peak, ys)
            n = 11
            alt = []
            for k in range(n * 8 + 1):
                u = k / (n * 8)
                x = xr + (xl - xr) * u
                dal = 22 * abs(math.sin(u * n * math.pi)) + 34 * math.sin(u * math.pi) + 5 * math.sin(u * 14 + tl * 2)
                alt.append((x, ys + dal))
            govde = [p for p in R if p[1] < ys] + alt + [p for p in L[::-1] if p[1] < ys]
            d.polygon(govde, fill=(248, 250, 255, A_))
            # pileler
            for k in range(1, 10):
                u = k / 10
                x1 = xl + (xr - xl) * u
                x0 = 540 + (x1 - 540) * 0.10
                y1 = ys + 34 * math.sin(u * math.pi)
                d.line([(x0, peak + 45), (x0 + (x1 - x0) * 0.5 + 6 * math.sin(tl * 1.6 + k), (peak + y1) / 2 + 20), (x1, y1)],
                       fill=(208, 217, 238, A_), width=5, joint='curve')
            # dantel noktaları
            for k in range(n):
                u = (k + 0.5) / n
                x = xr + (xl - xr) * u
                y = ys + 34 * math.sin(u * math.pi) + 2
                d.ellipse((x - 6, y - 6, x + 6, y + 6), fill=(206, 216, 238, A_))
        if t_ejder is not None and tl > t_ejder:
            ejderha(d, 600, peak + 30 - 6 * math.sin(tl * 2.2), 0.6, int(A_ * clamp((tl - t_ejder) / 0.35)), faz=tl * 2.5)
        # ön tepeler
        d.polygon([(0, cy), (0, cy - 90), (240, cy - 140), (520, cy - 100), (780, cy - 150), (1080, cy - 110), (1080, cy)],
                  fill=(44, 36, 58, A_))
        d.rectangle((0, cy, W, H), fill=(36, 30, 48, A_))
        if korsaj and q > 0:
            ak = int(A_ * clamp(q * 2.5))
            cx, yb = 540, peak + 34   # bel hizası
            d.polygon([(cx - 78, yb - 170), (cx - 34, yb - 150), (cx, yb - 134), (cx + 34, yb - 150), (cx + 78, yb - 170),
                       (cx + 52, yb), (cx - 52, yb)], fill=(250, 251, 255, ak))
            for sg in (-1, 1):  # askılar
                d.line([(cx + sg * 70, yb - 164), (cx + sg * 46, yb - 214)], fill=(250, 251, 255, ak), width=12)
            for k in (-1, 0, 1):
                d.line([(cx + k * 26, yb - 128 - (12 if k else 0)), (cx + k * 18, yb - 12)], fill=(214, 221, 238, ak), width=4)
            d.rectangle((cx - 56, yb - 20, cx + 56, yb + 10), fill=(204, 42, 54, ak))
            d.polygon([(cx + 8, yb + 6), (cx + 40, yb + 112), (cx + 18, yb + 118), (cx - 8, yb + 8)], fill=(204, 42, 54, ak))
            d.polygon([(cx - 6, yb + 6), (cx - 26, yb + 92), (cx - 46, yb + 84), (cx - 22, yb + 6)], fill=(180, 34, 46, ak))
        if t_yildiz is not None and tl > t_yildiz:
            g = clamp((tl - t_yildiz) / 0.6) * a
            for sx, ph in ((468, 0.0), (612, 1.4)):
                yy = peak - 285
                tw = 0.75 + 0.25 * math.sin(tl * 4 + ph)
                comp(fr, with_alpha(blob('#FFE9B8', 170, 0.8), g * tw), sx - 85, yy - 85)
                r = 22 * tw
                d = ImageDraw.Draw(fr, 'RGBA')
                d.polygon([(sx, yy - r * 1.7), (sx + r * 0.36, yy - r * 0.36), (sx + r * 1.7, yy), (sx + r * 0.36, yy + r * 0.36),
                           (sx, yy + r * 1.7), (sx - r * 0.36, yy + r * 0.36), (sx - r * 1.7, yy), (sx - r * 0.36, yy - r * 0.36)],
                          fill=(255, 244, 214, int(255 * g)))
        # hafif kar
        if q > 0.3:
            d = ImageDraw.Draw(fr, 'RGBA')
            for x, ph, b, f in tane:
                y = peak - 260 + ((ph + tl * 0.11 * b) % 1.0) * (cy - peak + 300)
                r = 2.5 + 2.5 * b
                xx = x + 14 * math.sin(tl * 1.3 + f)
                d.ellipse((xx - r, y - r, xx + r, y + r), fill=(255, 255, 255, int(150 * a * b * clamp((q - 0.3) / 0.4))))
    return Dyn(fn)


def zirve_dyn(t0=0.0, base=1380, t_ates=None, t_koru=None, ac='#FF9A62', s_ejder=1.7):
    """Zirvede karşılaşma: sağda büyük ejderha alevi havaya püskürtür (kimseye değmez), solda Er kollarını açıp
    beyaz gelinlikli Cis'in önüne geçer. Çizim base-620 ile ekranın altı arasında."""
    def fn(fr, tl, dur):
        a = _a(tl, dur, t0)
        if a <= 0:
            return
        A_ = int(255 * a)
        ates = t_ates is not None and tl > t_ates
        if ates:
            g = clamp((tl - t_ates) / 0.3) * a
            comp(fr, with_alpha(blob(ac, 1100, 0.6), g * (0.8 + 0.2 * math.sin(tl * 9))), -120, base - 900)
        d = ImageDraw.Draw(fr, 'RGBA')
        # arka sivri kayalar + karlı zemin
        for (x, h, w) in ((90, 250, 260), (330, 170, 240), (980, 330, 340)):
            d.polygon([(x - w / 2, base), (x - 10, base - h), (x + w / 2, base)], fill=(70, 60, 88, A_))
            d.polygon([(x - 10 - w * 0.12, base - h * 0.74), (x - 10, base - h), (x - 10 + w * 0.13, base - h * 0.74),
                       (x - 4, base - h * 0.66)], fill=(232, 238, 252, A_))
        d.polygon([(0, base - 34), (260, base - 58), (560, base - 30), (820, base - 62), (1080, base - 40), (1080, H),
                   (0, H)], fill=(226, 233, 248, A_))
        d.polygon([(0, base + 34), (400, base + 16), (760, base + 40), (1080, base + 20), (1080, H), (0, H)],
                  fill=(200, 210, 232, A_))
        # ejderha (sağda, sola bakar)
        mx, my = ejderha(d, 800, base + 6 - 5 * math.sin(tl * 2.2), s_ejder, A_, faz=tl * 2.5)
        if ates:
            ua = clamp((tl - t_ates) / 0.45)
            uz = 440 * ua
            _alev_dili(d, mx, my, mx - uz * 0.96, my - uz * 0.34, 52, int(A_ * ua), tl)
        # Cis ve Er
        p = eo3(clamp((tl - t_koru) / 0.6)) if t_koru is not None and tl > t_koru else 0.0
        prenses(d, 170, base + 44, 1.2, A_, elbise=(248, 249, 254))
        yigit(d, 360 - 50 * p, base + 50, 1.3, A_, kol=0.15 + 0.45 * p)
    return Dyn(fn)


# ------------------------------------------------------------ Erciyes ile Ali Dağı 3: Ali Baba ile Hasan Baba, kar ve kor taşıyan mendil
def mendil_ciz(d, cx, cy, s, A_, ic='kor', tl=0.0):
    """Uçlarından toplanmış işlemeli mendil; içinde kar ya da kor. (cx, cy): mendilin ağız ortası.
    Çizim cx±190*s, cy-150*s ile cy+150*s arasında."""
    beyaz, golge, isleme = (248, 244, 236, A_), (222, 214, 204, A_), (200, 60, 66, A_)
    # arka iki uç
    for sg in (-1, 1):
        d.polygon([(cx + sg * 40 * s, cy - 10 * s), (cx + sg * 96 * s, cy - 92 * s), (cx + sg * 128 * s, cy + 2 * s)], fill=golge)
    # içindekiler
    if ic == 'kar':
        for k, (dx, dy, r) in enumerate([(-72, -14, 42), (70, -12, 44), (-26, -46, 50), (32, -50, 48), (0, -14, 56)]):
            d.ellipse((cx + (dx - r) * s, cy + (dy - r) * s, cx + (dx + r) * s, cy + (dy + r) * s), fill=(246, 250, 255, A_))
        for dx, dy, r in [(-40, -38, 18), (44, -34, 16), (6, -66, 14)]:
            d.ellipse((cx + (dx - r) * s, cy + (dy - r) * s, cx + (dx + r) * s, cy + (dy + r) * s), fill=(208, 224, 246, A_))
    else:
        for k, (dx, dy, r) in enumerate([(-80, -12, 36), (78, -12, 38), (-38, -42, 40), (36, -46, 42), (0, -14, 46), (-2, -72, 30)]):
            n = 0.5 + 0.5 * math.sin(tl * 5 + k * 1.7)
            d.ellipse((cx + (dx - r) * s, cy + (dy - r) * s, cx + (dx + r) * s, cy + (dy + r) * s), fill=(74, 28, 24, A_))
            q = r * 0.78
            d.ellipse((cx + (dx - q) * s, cy + (dy - q) * s, cx + (dx + q) * s, cy + (dy + q) * s),
                      fill=(255, int(92 + 70 * n), int(24 + 30 * n), A_))
            q = r * 0.36
            d.ellipse((cx + (dx - q) * s, cy + (dy - q) * s, cx + (dx + q) * s, cy + (dy + q) * s),
                      fill=(255, int(205 + 40 * n), int(90 + 60 * n), A_))
    # ön gövde (torba)
    pts = [(cx - 136 * s, cy - 4 * s)]
    for k in range(13):
        q = k / 12 * math.pi
        pts.append((cx - 136 * s * math.cos(q), cy + 138 * s * math.sin(q) ** 0.8))
    pts += [(cx + 136 * s, cy - 4 * s), (cx + 70 * s, cy + 14 * s), (cx, cy + 4 * s), (cx - 70 * s, cy + 14 * s)]
    d.polygon(pts, fill=beyaz)
    # ön iki uç (yana sarkan)
    for sg in (-1, 1):
        d.polygon([(cx + sg * 96 * s, cy - 2 * s), (cx + sg * 186 * s, cy - 58 * s), (cx + sg * 134 * s, cy + 34 * s)], fill=beyaz)
        d.line([(cx + sg * 172 * s, cy - 44 * s), (cx + sg * 132 * s, cy + 20 * s)], fill=isleme, width=max(2, int(5 * s)))
    # kıvrımlar ve kırmızı işleme
    for dx in (-78, -30, 30, 78):
        d.line([(cx + dx * s, cy + 22 * s), (cx + dx * 0.55 * s, cy + (118 if abs(dx) < 50 else 96) * s)], fill=golge, width=max(2, int(5 * s)))
    for dx, dy in ((-54, 62), (0, 54), (54, 62)):
        r = 13 * s
        x, y = cx + dx * s, cy + dy * s
        d.polygon([(x, y - r), (x + r, y), (x, y + r), (x - r, y)], fill=isleme)
        d.ellipse((x - 4 * s, y - 4 * s, x + 4 * s, y + 4 * s), fill=beyaz)


def mendil_dyn(cx=540, cy=980, s=1.6, t0=0.0, ic='kor', ac='#FF9A62'):
    """Büyük mendil: ic='kor' ise kızıl ışıma ve yükselen kıvılcımlar, ic='kar' ise soğuk ışıma ve süzülen kar taneleri."""
    rng = random.Random(17)
    tane = [(rng.uniform(-1, 1), rng.uniform(0, 1), rng.uniform(0.6, 1.0), rng.uniform(0, 6.28)) for _ in range(22)]

    def fn(fr, tl, dur):
        u = tl - t0
        if u <= 0:
            return
        a = clamp(u / 0.3) * out_alpha(tl, dur)
        A_ = int(255 * a)
        sc = s * (0.82 + 0.18 * eback(clamp(u / 0.45)))
        y = cy + 6 * math.sin(tl * 2.1)
        g = blob('#FF6A1E' if ic == 'kor' else '#CFE4FF', int(620 * s), 0.75 if ic == 'kor' else 0.5)
        comp(fr, with_alpha(g, a * (0.82 + 0.18 * math.sin(tl * 7 if ic == 'kor' else tl * 2))), cx - g.width / 2, y - 60 * sc - g.height / 2)
        d = ImageDraw.Draw(fr, 'RGBA')
        mendil_ciz(d, cx, y, sc, A_, ic, tl)
        for (ux, ph, b, f) in tane:
            q = (ph + tl * (0.5 if ic == 'kor' else 0.22) * b) % 1.0
            x = cx + ux * 96 * sc + 16 * sc * math.sin(tl * 2 + f)
            if ic == 'kor':
                yy, r, renk = y - 90 * sc - q * 190 * sc, (5.5 - 3.5 * q) * b * s ** 0.5, (255, int(220 - 110 * q), 70)
            else:
                yy, r, renk = y - 120 * sc - (1 - q) * 120 * sc, 5 * b * s ** 0.5, (255, 255, 255)
            ak = A_ * math.sin(math.pi * q) * 0.95
            d.ellipse((x - r, yy - r, x + r, yy + r), fill=renk + (int(ak),))
    return Dyn(fn)


def dervis(d, x, base, s, A_, hirka=(70, 104, 92), oturan=False, el=None):
    """Yüzsüz ermiş: uzun hırka, ak sakal, sarıklı külah. el: (dx, dy) sağ/sol elin yeri (gövdeye göre, *s ile çarpılır).
    Ayakta base-262*s, otururken base-206*s ile base arasında."""
    koyu = tuple(max(0, c - 26) for c in hirka)
    if oturan:
        d.ellipse((x - 92 * s, base - 46 * s, x + 92 * s, base + 4 * s), fill=koyu + (A_,))
        bel, omuz = base - 34 * s, base - 132 * s
        d.polygon([(x - 56 * s, bel + 8 * s), (x + 56 * s, bel + 8 * s), (x + 32 * s, omuz), (x - 32 * s, omuz)], fill=hirka + (A_,))
    else:
        omuz = base - 188 * s
        d.polygon([(x - 34 * s, omuz), (x + 34 * s, omuz), (x + 60 * s, base - 4 * s), (x - 60 * s, base - 4 * s)], fill=hirka + (A_,))
        d.line([(x, omuz + 20 * s), (x, base - 6 * s)], fill=koyu + (A_,), width=max(2, int(6 * s)))
        d.rectangle((x - 42 * s, base - 112 * s, x + 42 * s, base - 98 * s), fill=(226, 214, 190, A_))
    ex, ey = el if el else (52, 70)
    for sg in ((1 if ex > 0 else -1), (-1 if ex > 0 else 1)):
        hx, hy = (x + ex * s, omuz + ey * s) if sg == (1 if ex > 0 else -1) else (x + sg * 50 * s, omuz + 74 * s)
        d.line([(x + sg * 28 * s, omuz + 14 * s), (hx, hy)], fill=koyu + (A_,), width=max(4, int(19 * s)))
        d.ellipse((hx - 9 * s, hy - 9 * s, hx + 9 * s, hy + 9 * s), fill=TEN + (A_,))
    hr, hy = 28 * s, omuz - 18 * s
    d.ellipse((x - hr, hy - hr, x + hr, hy + hr), fill=TEN + (A_,))
    # ak sakal
    d.polygon([(x - hr * 0.98, hy + hr * 0.1), (x + hr * 0.98, hy + hr * 0.1), (x + hr * 0.62, hy + hr * 1.5), (x, hy + hr * 2.35),
               (x - hr * 0.62, hy + hr * 1.5)], fill=(240, 240, 236, A_))
    # külah + sarık
    d.polygon([(x - hr * 0.8, hy - hr * 0.7), (x - hr * 0.5, hy - hr * 2.0), (x + hr * 0.5, hy - hr * 2.0), (x + hr * 0.8, hy - hr * 0.7)],
              fill=(150, 112, 74, A_))
    d.rounded_rectangle((x - hr * 1.12, hy - hr * 1.15, x + hr * 1.12, hy - hr * 0.42), radius=int(hr * 0.35), fill=(246, 243, 234, A_))


def dervis_dyn(x, base, s, t0=0.0, hirka=(70, 104, 92), tasi=None, t_tasi=0.0, yuru=None, yon=1):
    """Ayakta ermiş; tasi='kar' / 'kor' ise elinde küçük mendil taşır. yuru=(x_hedef, t_bas, sure)."""
    def fn(fr, tl, dur):
        u = tl - t0
        if u <= 0:
            return
        a = clamp(u / 0.3) * out_alpha(tl, dur)
        A_ = int(255 * a)
        sc = s * (0.88 + 0.12 * eback(clamp(u / 0.4)))
        xx, bob = x, 0.0
        if yuru is not None:
            hx, tb, su = yuru
            p = clamp((tl - tb) / su) if tl > tb else 0.0
            xx = x + (hx - x) * (p * p * (3 - 2 * p))
            if 0 < p < 1:
                bob = 7 * s * abs(math.sin(tl * 7))
        b = base - bob
        am = clamp((tl - t_tasi) / 0.3) * a if tasi else 0.0
        mx, my = xx + yon * 92 * sc, b - 116 * sc
        if am > 0:
            g = blob('#FF6A1E' if tasi == 'kor' else '#CFE4FF', int(330 * s), 0.8 if tasi == 'kor' else 0.55)
            comp(fr, with_alpha(g, am * (0.85 + 0.15 * math.sin(tl * 7))), mx - g.width / 2, my - 20 * sc - g.height / 2)
        d = ImageDraw.Draw(fr, 'RGBA')
        dervis(d, xx, b, sc, A_, hirka=hirka, el=(yon * 74, 60) if tasi else None)
        if am > 0:
            mendil_ciz(d, mx, my, 0.42 * sc, int(255 * am), tasi, tl)
            if tasi == 'kor':
                for k in range(5):
                    q = (tl * 0.6 + k * 0.2) % 1.0
                    r = (4.5 - 2.8 * q) * s
                    px, py = mx + 26 * sc * math.sin(k * 2.4 + tl), my - 40 * sc - q * 90 * sc
                    d.ellipse((px - r, py - r, px + r, py + r), fill=(255, int(215 - 100 * q), 70, int(230 * am * (1 - q))))
    return Dyn(fn)


def _ali_dagi(d, x, base, w, h, A_, renk=(116, 98, 74)):
    """Ali Dağı: karsız, yuvarlak hatlı, üç tepeli. (x, base): taban ortası."""
    pts = []
    for k in range(41):
        u = -1 + 2 * k / 40
        govde = (1 - abs(u) ** 1.9) * 0.80
        tepe = 0.22 * math.exp(-((u + 0.02) / 0.15) ** 2) + 0.13 * math.exp(-((u + 0.38) / 0.12) ** 2) + 0.12 * math.exp(-((u - 0.36) / 0.12) ** 2)
        pts.append((x + u * w / 2, base - h * min(1.0, govde + tepe)))
    d.polygon(pts + [(x + w / 2, base), (x - w / 2, base)], fill=renk + (A_,))
    koyu = tuple(max(0, c - 22) for c in renk)
    d.polygon([p for p in pts if p[0] >= x] + [(x + w / 2, base), (x + w * 0.10, base)], fill=koyu + (A_,))
    for k in range(9):  # çalılar
        u = -0.72 + k * 0.18
        yy = base - h * (0.12 + 0.2 * ((k * 37) % 10) / 10) * (1 - abs(u) * 0.6)
        d.ellipse((x + u * w / 2 - 11, yy - 8, x + u * w / 2 + 11, yy + 8), fill=(84, 104, 62, A_))


def _hasan_dagi(d, x, base, w, h, A_):
    """Hasan Dağı: karlı, iki zirveli volkan."""
    d.polygon([(x - w / 2, base), (x - w * 0.10, base - h), (x - w * 0.02, base - h * 0.93), (x + w * 0.03, base - h * 0.80),
               (x + w * 0.15, base - h * 0.86), (x + w / 2, base)], fill=(96, 92, 124, A_))
    d.polygon([(x - w * 0.02, base - h * 0.93), (x + w * 0.03, base - h * 0.80), (x + w * 0.15, base - h * 0.86), (x + w / 2, base),
               (x + w * 0.06, base)], fill=(76, 72, 102, A_))
    d.polygon([(x - w * 0.21, base - h * 0.725), (x - w * 0.10, base - h), (x - w * 0.02, base - h * 0.93), (x + w * 0.03, base - h * 0.80),
               (x + w * 0.15, base - h * 0.86), (x + w * 0.215, base - h * 0.70), (x + w * 0.15, base - h * 0.74), (x + w * 0.09, base - h * 0.64),
               (x + w * 0.02, base - h * 0.71), (x - w * 0.06, base - h * 0.60), (x - w * 0.13, base - h * 0.72)], fill=(240, 245, 255, A_))


def kardes_daglar_dyn(t0=0.0, base=1330, t_ali=0.3, t_hasan=0.6):
    """Arkada soluk, karlı Erciyes; önde solda Ali Dağı, sağda Hasan Dağı yerden yükselir. Çizim base-640 ile ekranın altı arasında."""
    def fn(fr, tl, dur):
        a = _a(tl, dur, t0)
        if a <= 0:
            return
        A_ = int(255 * a)
        comp(fr, with_alpha(blob('#AFC4FF', 900, 0.35), a), 540 - 450, base - 980)
        d = ImageDraw.Draw(fr, 'RGBA')
        z = base - 640
        d.polygon([(40, base), (330, z + 260), (470, z + 70), (540, z), (610, z + 66), (665, z + 54), (770, z + 230), (1040, base)], fill=(70, 66, 98, A_))
        d.polygon([(395, z + 172), (470, z + 70), (540, z), (610, z + 66), (665, z + 54), (735, z + 172), (680, z + 150), (640, z + 200),
                   (580, z + 150), (520, z + 214), (460, z + 156)], fill=(206, 216, 240, A_))
        for tt, cizim in ((t_hasan, 'h'), (t_ali, 'a')):
            if tl > tt:
                p = eback(clamp((tl - tt) / 0.5), 1.2)
                ad = int(A_ * clamp((tl - tt) / 0.2))
                if cizim == 'h':
                    _hasan_dagi(d, 800, base + 10, 560, 380 * p, ad)
                else:
                    _ali_dagi(d, 270, base + 10, 560, 310 * p, ad)
        d.polygon([(0, base - 20), (300, base + 6), (560, base - 24), (820, base + 4), (1080, base - 18), (1080, H), (0, H)], fill=(44, 38, 52, A_))
    return Dyn(fn)


def yol_dyn(t0=0.0, base=1330, sahne='yaz'):
    """Yol sahnesi. 'yaz': ağustos güneşi, sararmış bozkır, arkada Ali Dağı. 'kis': arkada karlı Hasan Dağı, alacakaranlık."""
    def fn(fr, tl, dur):
        a = _a(tl, dur, t0)
        if a <= 0:
            return
        A_ = int(255 * a)
        if sahne == 'yaz':
            gx, gy = 880, base - 470
            comp(fr, with_alpha(blob('#FFC24A', 760, 0.75), a * (0.9 + 0.1 * math.sin(tl * 3))), gx - 380, gy - 380)
        d = ImageDraw.Draw(fr, 'RGBA')
        if sahne == 'yaz':
            for k in range(12):
                q = k * math.pi / 6 + tl * 0.25
                d.line([(gx + 92 * math.cos(q), gy + 92 * math.sin(q)), (gx + 128 * math.cos(q), gy + 128 * math.sin(q))], fill=(255, 206, 92, A_), width=10)
            d.ellipse((gx - 74, gy - 74, gx + 74, gy + 74), fill=(255, 206, 92, A_))
            _ali_dagi(d, 330, base - 60, 760, 300, A_, renk=(104, 86, 70))
            d.polygon([(0, base - 60), (360, base - 96), (720, base - 58), (1080, base - 92), (1080, H), (0, H)], fill=(128, 100, 58, A_))
            d.polygon([(0, base + 40), (400, base + 14), (760, base + 44), (1080, base + 18), (1080, H), (0, H)], fill=(104, 80, 48, A_))
            for k in range(16):
                x = (k * 173) % 1080
                y = base + 80 + (k * 61) % 150
                for dx in (-8, 0, 8):
                    d.line([(x, y), (x + dx + 3 * math.sin(tl * 2 + k), y - 26)], fill=(196, 160, 84, A_), width=4)
        else:
            _hasan_dagi(d, 650, base - 60, 860, 480, A_)
            d.polygon([(0, base - 60), (360, base - 96), (720, base - 58), (1080, base - 92), (1080, H), (0, H)], fill=(58, 52, 76, A_))
            d.polygon([(0, base + 40), (400, base + 14), (760, base + 44), (1080, base + 18), (1080, H), (0, H)], fill=(46, 41, 62, A_))
    return Dyn(fn)


def sohbet_dyn(t0=0.0, base=1340, ac='#FF9A62'):
    """Gece sohbeti: kilim üstünde karşılıklı oturan Ali Baba ile Hasan Baba; aralarında kor ve kar dolu iki mendil.
    Çizim base-640 (ay) ile ekranın altı arasında."""
    rng = random.Random(29)
    yildiz = [(rng.uniform(40, 1040), rng.uniform(base - 700, base - 330), rng.uniform(1.5, 3.6), rng.uniform(0, 6.28)) for _ in range(34)]

    def fn(fr, tl, dur):
        a = _a(tl, dur, t0)
        if a <= 0:
            return
        A_ = int(255 * a)
        comp(fr, with_alpha(blob('#FFF0C4', 420, 0.5), a), 800 - 210, base - 590 - 210)
        d = ImageDraw.Draw(fr, 'RGBA')
        d.ellipse((800 - 62, base - 590 - 62, 800 + 62, base - 590 + 62), fill=(255, 240, 200, A_))
        for (x, y, r, f) in yildiz:
            if math.hypot(x - 800, y - (base - 590)) > 90:
                d.ellipse((x - r, y - r, x + r, y + r), fill=(255, 255, 255, int(A_ * (0.45 + 0.4 * math.sin(tl * 3 + f)))))
        _ali_dagi(d, 210, base - 90, 620, 250, A_, renk=(72, 62, 70))
        _hasan_dagi(d, 860, base - 90, 620, 320, A_)
        d.polygon([(0, base - 90), (360, base - 116), (720, base - 88), (1080, base - 112), (1080, H), (0, H)], fill=(44, 40, 58, A_))
        # kilim
        d.polygon([(150, base - 46), (930, base - 46), (1010, base + 74), (70, base + 74)], fill=(150, 44, 50, A_))
        d.polygon([(186, base - 32), (894, base - 32), (952, base + 58), (128, base + 58)], outline=(236, 190, 90, A_), width=6)
        for k in range(9):
            x = 210 + k * 82.5
            d.polygon([(x, base - 4), (x + 22, base + 14), (x, base + 32), (x - 22, base + 14)], fill=(236, 190, 90, A_) if k % 2 else (60, 96, 110, A_))
        g = blob(ac, 620, 0.75)
        comp(fr, with_alpha(g, a * (0.8 + 0.2 * math.sin(tl * 6))), 470 - 310, base - 80 - 310)
        d = ImageDraw.Draw(fr, 'RGBA')
        s = 1.35 + 0.01 * math.sin(tl * 2)
        dervis(d, 250, base + 22, s, A_, hirka=(124, 74, 52), oturan=True, el=(62, 76))
        dervis(d, 830, base + 22, s, A_, hirka=(64, 98, 122), oturan=True, el=(-62, 76))
        mendil_ciz(d, 462, base - 36, 0.52, A_, 'kor', tl)
        mendil_ciz(d, 636, base - 36, 0.52, A_, 'kar', tl)
        for k in range(8):
            q = (tl * 0.5 + k / 8) % 1.0
            r = 5 - 3.2 * q
            px, py = 462 + 34 * math.sin(k * 2.1 + tl), base - 84 - q * 170
            d.ellipse((px - r, py - r, px + r, py + r), fill=(255, int(215 - 100 * q), 70, int(A_ * (1 - q))))
    return Dyn(fn)


def parasut_dyn(t0=0.0, base=1180, ac='#FF9A62', t_ucus=0.0):
    """Bugünkü Ali Dağı: üç tepeli dağın üzerinde süzülen yamaç paraşütleri (pilotlar küçük siluet).
    Çizim base-560 ile ekranın altı arasında."""
    col = hexc(ac)[:3]
    ucan = [(190, 480, 1.25, 12, col, 0.0), (560, 320, 0.95, 8, (92, 190, 230), 2.0), (880, 455, 1.1, 6, (250, 206, 84), 4.1)]

    def fn(fr, tl, dur):
        a = _a(tl, dur, t0)
        if a <= 0:
            return
        A_ = int(255 * a)
        comp(fr, with_alpha(blob('#FFCF9A', 1000, 0.4), a), 540 - 500, base - 760)
        d = ImageDraw.Draw(fr, 'RGBA')
        _hasan_dagi(d, 830, base - 10, 700, 250, int(A_ * 0.55))
        _ali_dagi(d, 520, base + 30, 1120, 330, A_, renk=(122, 102, 76))
        d.polygon([(0, base + 10), (330, base + 34), (640, base + 6), (1080, base + 30), (1080, H), (0, H)], fill=(44, 38, 52, A_))
        for (x, yy, s, hiz, c, f) in ucan:
            u = tl - t_ucus
            px = x + hiz * u + 10 * math.sin(tl * 1.1 + f)
            py = base - yy + 12 * math.sin(tl * 1.5 + f)
            koyu = tuple(int(v * 0.72) for v in c)
            # kanat: yay biçimli kanopi
            ust, alt = [], []
            for k in range(13):
                q = -1 + 2 * k / 12
                ust.append((px + q * 92 * s, py + (q * q) * 46 * s - 30 * s))
                alt.append((px + q * 84 * s, py + (q * q) * 40 * s - 2 * s))
            d.polygon(ust + alt[::-1], fill=tuple(c) + (A_,))
            for k in range(2, 12, 2):
                d.line([ust[k], alt[k]], fill=koyu + (A_,), width=max(2, int(3 * s)))
            for k in (0, 3, 6, 9, 12):
                d.line([alt[k], (px, py + 118 * s)], fill=(235, 235, 240, int(A_ * 0.7)), width=2)
            d.ellipse((px - 9 * s, py + 108 * s, px + 9 * s, py + 126 * s), fill=TEN + (A_,))
            d.rounded_rectangle((px - 11 * s, py + 122 * s, px + 11 * s, py + 158 * s), radius=int(8 * s), fill=koyu + (A_,))
    return Dyn(fn)


# ------------------------------------------------------------ Akdamar ve Tamara: Van Gölü, ada, kilise, fener, yüzen çoban
def _kilise(d, x, base, s, A_, gece=True):
    """Akdamar Kilisesi (sade): haç planlı taş gövde, kasnak ve sivri külah. base-232*s ile base arasında."""
    tas, koyu, cati = ((150, 106, 84), (116, 80, 66), (92, 66, 60)) if gece else ((206, 142, 104), (172, 112, 82), (140, 92, 70))
    tas, koyu, cati = tas + (A_,), koyu + (A_,), cati + (A_,)
    cam = (255, 214, 130, A_) if gece else (70, 48, 40, A_)
    d.rectangle((x - 92 * s, base - 74 * s, x + 92 * s, base), fill=koyu)
    d.polygon([(x - 98 * s, base - 74 * s), (x + 98 * s, base - 74 * s), (x + 60 * s, base - 98 * s), (x - 60 * s, base - 98 * s)], fill=cati)
    d.rectangle((x - 44 * s, base - 100 * s, x + 44 * s, base), fill=tas)
    d.polygon([(x - 52 * s, base - 98 * s), (x + 52 * s, base - 98 * s), (x, base - 136 * s)], fill=cati)
    d.rectangle((x - 34 * s, base - 168 * s, x + 34 * s, base - 116 * s), fill=tas)
    d.polygon([(x - 41 * s, base - 168 * s), (x + 41 * s, base - 168 * s), (x, base - 226 * s)], fill=cati)
    for k in (-1, 0, 1):
        wx = x + k * 20 * s
        d.rectangle((wx - 4 * s, base - 156 * s, wx + 4 * s, base - 130 * s), fill=cam)
    d.rectangle((x - 7 * s, base - 88 * s, x + 7 * s, base - 56 * s), fill=cam)
    for sg in (-1, 1):
        d.rectangle((x + sg * 68 * s - 6 * s, base - 54 * s, x + sg * 68 * s + 6 * s, base - 28 * s), fill=cam)
    d.pieslice((x - 15 * s, base - 50 * s, x + 15 * s, base - 20 * s), 180, 360, fill=(52, 36, 34, A_))
    d.rectangle((x - 15 * s, base - 36 * s, x + 15 * s, base), fill=(52, 36, 34, A_))


def _akdamar_ada(d, x, cy, s, A_, gece=True):
    """Göldeki kayalık ada ve kilise. cy: su çizgisi. Genişlik ~520*s, yükseklik ~310*s."""
    kaya, ust = ((44, 46, 70), (52, 74, 78)) if gece else ((136, 118, 98), (112, 150, 92))
    d.polygon([(x - 260 * s, cy + 10 * s), (x - 224 * s, cy - 34 * s), (x - 150 * s, cy - 62 * s), (x - 40 * s, cy - 82 * s), (x + 70 * s, cy - 84 * s),
               (x + 150 * s, cy - 104 * s), (x + 214 * s, cy - 70 * s), (x + 262 * s, cy + 10 * s)], fill=kaya + (A_,))
    d.polygon([(x - 224 * s, cy - 34 * s), (x - 150 * s, cy - 62 * s), (x - 40 * s, cy - 82 * s), (x + 70 * s, cy - 84 * s), (x + 150 * s, cy - 104 * s),
               (x + 214 * s, cy - 70 * s), (x + 120 * s, cy - 64 * s), (x - 60 * s, cy - 56 * s)], fill=ust + (A_,))
    _kilise(d, x + 10 * s, cy - 74 * s, s, A_, gece)


def fener_ciz(fr, x, y, s, a, tl, guc=1.0):
    """Elde taşınan fener ve çevresindeki sıcak ışık. (x, y): fenerin ortası."""
    pul = 0.86 + 0.14 * math.sin(tl * 6.5)
    for cap, g in ((560, 0.55), (240, 0.9)):
        b = blob('#FFC45A', int(cap * s), g)
        comp(fr, with_alpha(b, a * guc * pul), x - b.width / 2, y - b.height / 2)
    d = ImageDraw.Draw(fr, 'RGBA')
    A_ = int(255 * a)
    d.arc((x - 13 * s, y - 42 * s, x + 13 * s, y - 14 * s), 180, 360, fill=(70, 52, 40, A_), width=max(2, int(4 * s)))
    d.rounded_rectangle((x - 17 * s, y - 24 * s, x + 17 * s, y + 24 * s), radius=int(6 * s), fill=(255, 226, 140, A_))
    d.rectangle((x - 20 * s, y - 29 * s, x + 20 * s, y - 20 * s), fill=(70, 52, 40, A_))
    d.rectangle((x - 20 * s, y + 20 * s, x + 20 * s, y + 29 * s), fill=(70, 52, 40, A_))
    d.ellipse((x - 7 * s, y - 13 * s, x + 7 * s, y + 13 * s), fill=(255, 250, 225, A_))


def tamara(d, x, base, s, A_, elbise=(176, 52, 74), kol=0.0, yon=-1):
    """Yüzsüz Tamara: uzun örgülü saç, başında ince yemeni, uzun elbise. kol: 0-1 fener tutan kolun yüksekliği.
    Fener tutan elin yerini döndürür."""
    sac = (44, 28, 24)
    hr, hy = 28 * s, base - 192 * s
    d.rounded_rectangle((x - hr * 1.15, hy - hr * 0.9, x + hr * 1.15, hy + hr * 1.9), radius=int(hr), fill=sac + (A_,))
    for k in range(5):
        d.ellipse((x - yon * 30 * s - 10 * s, hy + (40 + k * 17) * s, x - yon * 30 * s + 10 * s, hy + (62 + k * 17) * s), fill=sac + (A_,))
    d.polygon([(x - 26 * s, base - 158 * s), (x + 26 * s, base - 158 * s), (x + 18 * s, base - 116 * s), (x + 58 * s, base), (x - 58 * s, base),
               (x - 18 * s, base - 116 * s)], fill=elbise + (A_,))
    d.polygon([(x - 13 * s, base - 108 * s), (x + 13 * s, base - 108 * s), (x + 24 * s, base - 12 * s), (x - 24 * s, base - 12 * s)], fill=(236, 206, 150, A_))
    d.line([(x - 19 * s, base - 114 * s), (x + 19 * s, base - 114 * s)], fill=(240, 200, 90, A_), width=max(2, int(7 * s)))
    om = base - 144 * s
    ex, ey = x - yon * 42 * s, om + 62 * s
    d.line([(x - yon * 22 * s, om), (ex, ey)], fill=elbise + (A_,), width=max(3, int(13 * s)))
    d.ellipse((ex - 7 * s, ey - 7 * s, ex + 7 * s, ey + 7 * s), fill=TEN + (A_,))
    hx, hel = x + yon * (46 + 18 * kol) * s, om + (56 - 92 * kol) * s
    d.line([(x + yon * 22 * s, om), (hx, hel)], fill=elbise + (A_,), width=max(3, int(13 * s)))
    d.ellipse((hx - 7 * s, hel - 7 * s, hx + 7 * s, hel + 7 * s), fill=TEN + (A_,))
    d.ellipse((x - hr, hy - hr, x + hr, hy + hr), fill=TEN + (A_,))
    d.pieslice((x - hr - 2 * s, hy - hr - 4 * s, x + hr + 2 * s, hy + hr * 0.55), 180, 360, fill=(238, 226, 206, A_))
    d.line([(x - hr, hy - hr * 0.22), (x + hr, hy - hr * 0.22)], fill=(230, 180, 80, A_), width=max(2, int(5 * s)))
    return hx, hel


def kesis(d, x, base, s, A_):
    """Yüzsüz başkeşiş: uzun koyu cübbe, sivri kukuleta, ak sakal. Çizim base-268*s ile base arasında."""
    cub, koyu = (50, 44, 62), (34, 30, 44)
    hr, hy = 28 * s, base - 200 * s
    d.polygon([(x - 33 * s, base - 172 * s), (x + 33 * s, base - 172 * s), (x + 62 * s, base), (x - 62 * s, base)], fill=cub + (A_,))
    d.line([(x, base - 150 * s), (x, base - 4 * s)], fill=koyu + (A_,), width=max(2, int(6 * s)))
    for sg in (-1, 1):
        d.line([(x + sg * 27 * s, base - 158 * s), (x + sg * 54 * s, base - 92 * s)], fill=koyu + (A_,), width=max(4, int(20 * s)))
        d.ellipse((x + sg * 55 * s - 8 * s, base - 92 * s, x + sg * 55 * s + 8 * s, base - 76 * s), fill=TEN + (A_,))
    d.polygon([(x - 40 * s, hy + 34 * s), (x - 36 * s, hy - 14 * s), (x, hy - 68 * s), (x + 36 * s, hy - 14 * s), (x + 40 * s, hy + 34 * s)], fill=koyu + (A_,))
    d.ellipse((x - hr * 0.86, hy - hr * 0.74, x + hr * 0.86, hy + hr * 0.98), fill=TEN + (A_,))
    d.polygon([(x - hr * 0.86, hy + hr * 0.2), (x + hr * 0.86, hy + hr * 0.2), (x + hr * 0.55, hy + hr * 1.6), (x, hy + hr * 2.4), (x - hr * 0.55, hy + hr * 1.6)],
              fill=(226, 226, 228, A_))


def coban(d, x, base, s, A_, kol=0.1):
    """Yüzsüz genç çoban: keçe kepenek ve değnek."""
    d.line([(x + 62 * s, base), (x + 54 * s, base - 226 * s)], fill=(124, 86, 50, A_), width=max(3, int(8 * s)))
    d.arc((x + 18 * s, base - 252 * s, x + 56 * s, base - 206 * s), 180, 360, fill=(124, 86, 50, A_), width=max(3, int(8 * s)))
    kisi(d, x, base, s, (90, 120, 92), A_, tip='genc', kol=kol)
    for sg in (-1, 1):
        d.polygon([(x + sg * 30 * s, base - 166 * s), (x + sg * 8 * s, base - 162 * s), (x + sg * 12 * s, base - 58 * s), (x + sg * 46 * s, base - 52 * s)],
                  fill=(226, 214, 190, A_))


def koyun(d, x, base, s, A_, yon=1, faz=0.0):
    b = base - 3 * s * abs(math.sin(faz))
    for k in (-26, -12, 14, 28):
        d.line([(x + k * s, b - 22 * s), (x + k * s, base)], fill=(60, 50, 46, A_), width=max(2, int(7 * s)))
    for dx, dy, r in ((-30, -44, 24), (-8, -54, 27), (18, -52, 26), (34, -40, 22), (0, -36, 28)):
        d.ellipse((x + (dx - r) * s, b + (dy - r) * s, x + (dx + r) * s, b + (dy + r) * s), fill=(240, 236, 226, A_))
    hx, hy = x + yon * 60 * s, b - (46 - 8 * math.sin(faz * 0.5)) * s
    d.ellipse((hx - 17 * s, hy - 14 * s, hx + 17 * s, hy + 14 * s), fill=(74, 62, 58, A_))
    d.ellipse((hx - yon * 14 * s - 8 * s, hy - 16 * s, hx - yon * 14 * s + 8 * s, hy - 4 * s), fill=(60, 50, 46, A_))


def _yuzen(fr, x, y, s, A_, tl, yon=1):
    """Serbest stil yüzen yüzsüz genç; baş ve kulaç suyun üstünde, çevresinde halkalar."""
    d = ImageDraw.Draw(fr, 'RGBA')
    y = y + 5 * s * math.sin(tl * 2.6)
    for k in range(3):
        q = (tl * 0.55 + k / 3) % 1.0
        rw, rh = (70 + 120 * q) * s, (14 + 22 * q) * s
        d.ellipse((x - rw - yon * 20 * s, y + 10 * s - rh, x + rw - yon * 20 * s, y + 10 * s + rh), outline=(190, 226, 250, int(A_ * 0.5 * (1 - q))),
                  width=max(2, int(4 * s)))
    # suyun altındaki gövde
    d.polygon([(x - yon * 18 * s, y + 2 * s), (x - yon * 150 * s, y + 16 * s), (x - yon * 150 * s, y + 30 * s), (x - yon * 10 * s, y + 30 * s)],
              fill=(90, 120, 92, int(A_ * 0.55)))
    # kulaç: kol omuzdan öne doğru döner
    ph = tl * 4.2
    for of in (0.0, math.pi):
        c, sn = math.cos(ph + of), math.sin(ph + of)
        if sn <= -0.15:
            continue
        ox, oy = x - yon * 22 * s, y + 6 * s
        dx, dy = ox - yon * 46 * s * c, oy - 58 * s * max(0.0, sn)
        ex, ey = ox - yon * 84 * s * c, oy - 44 * s * max(0.0, sn)
        d.line([(ox, oy), (dx, dy), (ex, ey)], fill=(90, 120, 92, A_), width=max(4, int(17 * s)), joint='curve')
        d.ellipse((ex - 10 * s, ey - 10 * s, ex + 10 * s, ey + 10 * s), fill=TEN + (A_,))
    hr, hy = 27 * s, y - 16 * s
    d.ellipse((x - hr, hy - hr, x + hr, hy + hr), fill=TEN + (A_,))
    d.pieslice((x - hr - 2 * s, hy - hr - 4 * s, x + hr + 2 * s, hy + hr * 0.6), 180, 360, fill=(60, 40, 28, A_))
    # başın önündeki su çizgisi ve sıçrama
    d.ellipse((x - 46 * s, y + 4 * s, x + 46 * s, y + 24 * s), fill=(34, 84, 142, A_))
    d.arc((x - 50 * s, y - 2 * s, x + 50 * s, y + 24 * s), 190, 350, fill=(214, 238, 255, int(A_ * 0.9)), width=max(2, int(5 * s)))
    for k in range(5):
        q = (tl * 1.6 + k * 0.2) % 1.0
        px, py = x + yon * (46 + 30 * q + 8 * k) * s, y + 4 * s - (34 * q - 40 * q * q) * s * 1.4
        r = (5 - 3 * q) * s
        d.ellipse((px - r, py - r, px + r, py + r), fill=(220, 240, 255, int(A_ * (1 - q))))


def vangolu_dyn(t0=0.0, cy=1080, ada_x=770, ada_s=1.0, t_fener=None, kiz=True, yuzen=(), t_kesis=None, ac='#5AD9E6'):
    """Gece Van Gölü: ay, karlı dağlar, ada ve kilise. t_fener: adadaki Tamara'nın feneri yanar, ışığı suya yansır.
    yuzen: [(x0, x1, y, s, t_bas, sure, yon), ...] yüzen genç (t_bas'tan önce görünmez). t_kesis: kilisenin yanında başkeşiş belirir."""
    yildiz = [((k * 211 + 37) % W, 690 + (k * 67) % max(1, cy - 860), 2 + k % 3) for k in range(22)]

    def fn(fr, tl, dur):
        a = _a(tl, dur, t0)
        if a <= 0:
            return
        A_ = int(255 * a)
        d = ImageDraw.Draw(fr, 'RGBA')
        for k, (x, y, r) in enumerate(yildiz):
            p = 0.45 + 0.55 * abs(math.sin(tl * 1.3 + k))
            d.ellipse((x - r, y - r, x + r, y + r), fill=(235, 240, 255, int(A_ * p * 0.8)))
        # ay
        mx, my = 170, cy - 310
        comp(fr, with_alpha(blob('#DDE8FF', 300, 0.5), a), mx - 150, my - 150)
        d = ImageDraw.Draw(fr, 'RGBA')
        d.ellipse((mx - 46, my - 46, mx + 46, my + 46), fill=(246, 244, 226, A_))
        for dx, dy, r in ((-14, -10, 9), (14, 12, 12), (10, -20, 6)):
            d.ellipse((mx + dx - r, my + dy - r, mx + dx + r, my + dy + r), fill=(224, 222, 204, A_))
        # karlı dağlar
        for pts, kar in (([(-40, cy), (170, cy - 150), (300, cy - 200), (430, cy - 140), (620, cy)], (300, cy - 200, 64)),
                         ([(420, cy), (640, cy - 110), (800, cy - 70), (980, cy - 130), (1120, cy - 60), (1120, cy)], None)):
            d.polygon(pts, fill=(38, 48, 92, A_))
            if kar:
                kx, ky, w = kar
                d.polygon([(kx, ky), (kx - w * 1.05, ky + 25), (kx - w * 0.5, ky + 34), (kx - w * 0.1, ky + 24), (kx + w * 0.45, ky + 42), (kx + w, ky + 28)],
                          fill=(206, 218, 244, A_))
        # göl
        d.rectangle((0, cy, W, 1480), fill=(20, 52, 108, A_))
        d.rectangle((0, cy, W, cy + 46), fill=(30, 68, 130, A_))
        for k in range(8):
            w = 46 - k * 3 + 8 * math.sin(tl * 2 + k)
            d.line([(mx - w, cy + 22 + k * 40), (mx + w, cy + 22 + k * 40)], fill=(230, 236, 250, int(A_ * (0.34 - k * 0.035))), width=6)
        for k in range(16):
            yy = cy + 34 + (k * 47) % max(1, 1450 - cy)
            xx = (k * 173 + tl * (22 + k % 3 * 10)) % (W + 160) - 80
            d.line([(xx, yy), (xx + 64, yy)], fill=(140, 186, 236, int(A_ * 0.38)), width=4)
        _akdamar_ada(d, ada_x, cy, ada_s, A_, gece=True)
        fx, fy = ada_x - 196 * ada_s, cy - 8
        if t_kesis is not None and tl > t_kesis:
            u = tl - t_kesis
            kesis(d, ada_x + 150 * ada_s, cy - 78 * ada_s, 0.78 * ada_s * (0.85 + 0.15 * eback(clamp(u / 0.4))), int(A_ * clamp(u / 0.3)))
        if kiz:
            yak = t_fener is not None and tl > t_fener
            kk = clamp((tl - t_fener) / 0.5) if yak else 0.0
            hx, hy = tamara(d, fx + 10 * ada_s, cy - 30 * ada_s, 0.8 * ada_s, A_, kol=0.25 + 0.75 * eo3(kk))
            if yak:
                g = a * kk
                for k in range(9):
                    w = (54 + 10 * k + 10 * math.sin(tl * 3 + k)) * ada_s
                    xx = hx - k * 22 * ada_s
                    yy = cy + 20 + k * 30
                    d.line([(xx - w, yy), (xx + w, yy)], fill=(255, 206, 110, int(150 * g * (1 - k / 10))), width=7)
                fener_ciz(fr, hx, hy + 22 * ada_s, 0.85 * ada_s, g, tl)
        for (x0, x1, yy, s, tb, sure, yon) in yuzen:
            if tl < tb:
                continue
            u = tl - tb
            p = clamp(u / sure)
            p = p * p * (3 - 2 * p)
            _yuzen(fr, x0 + (x1 - x0) * p, yy, s, int(A_ * clamp(u / 0.35)), tl, yon)
    return Dyn(fn)


def ada_aksam_dyn(t0=0.0, base=1340, t_kesis=None, t_kiz=None):
    """Adaya yakından bakış (gündüz sonu): kilise, önünde başkeşiş ve kızı Tamara, arkada göl ve karlı dağ."""
    def fn(fr, tl, dur):
        a = _a(tl, dur, t0)
        if a <= 0:
            return
        A_ = int(255 * a)
        d = ImageDraw.Draw(fr, 'RGBA')
        uf = base - 250
        d.polygon([(-40, uf), (180, uf - 130), (330, uf - 200), (470, uf - 120), (680, uf)], fill=(94, 92, 148, A_))
        d.polygon([(330, uf - 200), (258, uf - 168), (300, uf - 158), (336, uf - 172), (372, uf - 154), (402, uf - 160)], fill=(236, 232, 244, A_))
        d.polygon([(560, uf), (800, uf - 110), (980, uf - 70), (1120, uf - 120), (1120, uf)], fill=(94, 92, 148, A_))
        d.rectangle((0, uf, W, base), fill=(46, 128, 158, A_))
        for k in range(12):
            yy = uf + 18 + (k * 41) % 200
            xx = (k * 191 + tl * (20 + k % 3 * 9)) % (W + 160) - 80
            d.line([(xx, yy), (xx + 70, yy)], fill=(176, 226, 236, int(A_ * 0.5)), width=4)
        d.polygon([(40, base), (110, base - 74), (260, base - 112), (540, base - 128), (830, base - 112), (970, base - 70), (1040, base)], fill=(150, 126, 100, A_))
        d.polygon([(110, base - 74), (260, base - 112), (540, base - 128), (830, base - 112), (970, base - 70), (880, base - 60), (200, base - 60)],
                  fill=(126, 156, 88, A_))
        d.rectangle((0, base - 8, W, 1480), fill=(112, 94, 76, A_))
        for k in range(26):
            rx, ry = (k * 137) % W, base + 14 + (k * 53) % 120
            d.ellipse((rx - 12, ry - 5, rx + 12, ry + 5), fill=(132, 112, 92, A_))
        _kilise(d, 540, base - 96, 2.0, A_, gece=False)
        if t_kesis is not None and tl > t_kesis:
            u = tl - t_kesis
            kesis(d, 215, base + 110, 1.45 * (0.85 + 0.15 * eback(clamp(u / 0.4))), int(A_ * clamp(u / 0.3)))
        if t_kiz is not None and tl > t_kiz:
            u = tl - t_kiz
            tamara(d, 855, base + 110, 1.5 * (0.85 + 0.15 * eback(clamp(u / 0.4))), int(A_ * clamp(u / 0.3)), kol=0.0)
    return Dyn(fn)


def kiyi_dyn(t0=0.0, base=1250, t_coban=0.2, t_kalp=None):
    """Karşı kıyı (gündüz): otlayan koyunlar, çoban; gölün ortasında küçük ada ve kilise."""
    def fn(fr, tl, dur):
        a = _a(tl, dur, t0)
        if a <= 0:
            return
        A_ = int(255 * a)
        d = ImageDraw.Draw(fr, 'RGBA')
        uf = base - 330
        d.polygon([(380, uf), (600, uf - 90), (800, uf - 160), (960, uf - 100), (1120, uf - 60), (1120, uf)], fill=(94, 92, 148, A_))
        d.polygon([(800, uf - 160), (738, uf - 132), (776, uf - 124), (806, uf - 136), (838, uf - 120), (868, uf - 130)], fill=(236, 232, 244, A_))
        d.polygon([(-40, uf), (120, uf - 70), (300, uf - 40), (460, uf)], fill=(94, 92, 148, A_))
        d.rectangle((0, uf, W, base + 20), fill=(46, 128, 158, A_))
        for k in range(14):
            yy = uf + 18 + (k * 43) % 300
            xx = (k * 191 + tl * (20 + k % 3 * 9)) % (W + 160) - 80
            d.line([(xx, yy), (xx + 70, yy)], fill=(176, 226, 236, int(A_ * 0.5)), width=4)
        _akdamar_ada(d, 760, uf + 60, 0.72, A_, gece=False)
        tamara(d, 640, uf + 40, 0.42, A_, kol=0.0)
        d.polygon([(0, base - 20), (260, base + 6), (620, base - 14), (1080, base + 18), (1080, 1480), (0, 1480)], fill=(96, 138, 74, A_))
        for k in range(40):
            gx, gy = (k * 97) % W, base + 40 + (k * 61) % (1450 - base)
            d.line([(gx, gy), (gx + 4 * math.sin(tl * 2 + k), gy - 16)], fill=(70, 110, 56, A_), width=4)
        for k, (kx, ky, ks, yn) in enumerate(((640, base + 100, 1.05, -1), (860, base + 170, 1.3, 1), (960, base + 70, 0.9, -1))):
            koyun(d, kx, ky, ks, A_, yn, tl * 2.2 + k * 1.7)
        if tl > t_coban:
            u = tl - t_coban
            coban(d, 300, base + 190, 1.75 * (0.85 + 0.15 * eback(clamp(u / 0.4))), int(A_ * clamp(u / 0.3)))
        if t_kalp is not None and tl > t_kalp:
            q = clamp((tl - t_kalp) / 1.3)
            for k in range(6):
                f = k / 5
                if f <= q:
                    r = 13 + 3 * math.sin(tl * 5 + k)
                    hx = 390 + (610 - 390) * f
                    hy = base - 190 + (uf - 60 - (base - 190)) * f - 90 * math.sin(math.pi * f)
                    c = (255, 110, 140, A_)
                    d.ellipse((hx - r, hy - r, hx, hy), fill=c)
                    d.ellipse((hx, hy - r, hx + r, hy), fill=c)
                    d.polygon([(hx - r, hy - r * 0.45), (hx + r, hy - r * 0.45), (hx, hy + r)], fill=c)
    return Dyn(fn)


# ------------------------------------------------------------ Akdamar ve Tamara 2: fırtınalı gece, başkeşişin sahte feneri
def _bulut(d, x, y, w, renk, A_):
    for dx, dy, r in ((-0.36, 0.06, 0.30), (-0.1, -0.12, 0.36), (0.2, -0.04, 0.32), (0.42, 0.08, 0.24), (0.0, 0.12, 0.34)):
        rx, ry = r * w, r * w * 0.6
        bx, by = x + dx * w, y + dy * w * 0.6
        d.ellipse((bx - rx, by - ry, bx + rx, by + ry), fill=renk + (A_,))


def kesis_fener(fr, x, base, s, A_, tl, a, isik=1.0):
    """Yüzsüz başkeşiş, sol eli havada, elinde yanan fener. Fenerin ortasını döndürür."""
    d = ImageDraw.Draw(fr, 'RGBA')
    cub, koyu = (50, 44, 62), (34, 30, 44)
    hr, hy = 28 * s, base - 200 * s
    d.polygon([(x - 33 * s, base - 172 * s), (x + 33 * s, base - 172 * s), (x + 62 * s, base), (x - 62 * s, base)], fill=cub + (A_,))
    d.line([(x, base - 150 * s), (x, base - 4 * s)], fill=koyu + (A_,), width=max(2, int(6 * s)))
    # sağ kol aşağıda, rüzgârda savrulan cübbe ucu
    d.line([(x + 27 * s, base - 158 * s), (x + 54 * s, base - 92 * s)], fill=koyu + (A_,), width=max(4, int(20 * s)))
    d.ellipse((x + 47 * s, base - 92 * s, x + 63 * s, base - 76 * s), fill=TEN + (A_,))
    sav = 10 * s * math.sin(tl * 5.0)
    d.polygon([(x + 50 * s, base - 30 * s), (x + 62 * s, base), (x + 92 * s + sav, base - 18 * s)], fill=cub + (A_,))
    # sol kol yukarıda
    ex, ey = x - 70 * s, base - 214 * s
    d.line([(x - 27 * s, base - 158 * s), (x - 52 * s, base - 186 * s), (ex, ey)], fill=koyu + (A_,), width=max(4, int(20 * s)), joint='curve')
    d.polygon([(x - 40 * s, hy + 34 * s), (x - 36 * s, hy - 14 * s), (x, hy - 68 * s), (x + 36 * s, hy - 14 * s), (x + 40 * s, hy + 34 * s)], fill=koyu + (A_,))
    d.ellipse((x - hr * 0.86, hy - hr * 0.74, x + hr * 0.86, hy + hr * 0.98), fill=TEN + (A_,))
    d.polygon([(x - hr * 0.86, hy + hr * 0.2), (x + hr * 0.86, hy + hr * 0.2), (x + hr * 0.55, hy + hr * 1.6), (x, hy + hr * 2.4), (x - hr * 0.55, hy + hr * 1.6)],
              fill=(226, 226, 228, A_))
    fs = 1.1 * s
    fx, fy = ex, ey + 36 * fs
    fener_ciz(fr, fx, fy, fs, a, tl, guc=isik)
    d = ImageDraw.Draw(fr, 'RGBA')
    d.ellipse((ex - 9 * s, ey - 9 * s, ex + 9 * s, ey + 9 * s), fill=TEN + (A_,))
    return fx, fy


def firtina_dyn(t0=0.0, cy=1130, ada_x=640, ada_s=1.25, t_kesis=None, fener=None, yuzen=None, simsek=(), ac='#5AD9E6'):
    """Fırtınalı gece Van Gölü: kara bulutlar, yağmur, şimşek, köpüklü dalgalar, ada ve kilise.
    t_kesis: başkeşiş elinde fenerle adanın kıyısında belirir (None: hiç yok, negatif: baştan var).
    fener: (t_bas, genlik, hiz) -> t_bas'tan sonra fener kıyı boyunca sağa sola kayar (genlik px, hiz rad/sn).
    yuzen: (t_bas, x0, y, s, yorgun) -> yüzen genç ışığın peşinden gider; yorgun (0-1) arttıkça çırpınır.
    simsek: şimşek çakma anları (sahne içi saniye)."""
    fx0 = ada_x - 150 * ada_s
    ks = 0.78 * ada_s
    tepe = cy - 400

    def kesis_x(tl):
        if fener is None or tl < fener[0]:
            return fx0
        tb, gen, hiz = fener
        u = tl - tb
        return fx0 + gen * math.sin(hiz * u) * clamp(u / 0.5)

    def fn(fr, tl, dur):
        a = _a(tl, dur, t0)
        if a <= 0:
            return
        A_ = int(255 * a)
        d = ImageDraw.Draw(fr, 'RGBA')
        # kara bulutlar (ay görünmüyor)
        for k, (bx, by, w, r) in enumerate(((150, tepe + 60, 400, (40, 44, 70)), (560, tepe + 50, 440, (46, 50, 80)), (960, tepe + 64, 400, (40, 44, 70)),
                                           (330, tepe + 120, 380, (54, 58, 88)), (800, tepe + 126, 400, (54, 58, 88)))):
            _bulut(d, (bx + tl * (14 + 6 * k)) % (W + 400) - 200, by, w, r, A_)
        # karlı dağlar (koyu)
        for pts, kar in (([(-40, cy), (170, cy - 150), (300, cy - 200), (430, cy - 140), (620, cy)], (300, cy - 200, 64)),
                         ([(420, cy), (640, cy - 110), (800, cy - 70), (980, cy - 130), (1120, cy - 60), (1120, cy)], None)):
            d.polygon(pts, fill=(28, 34, 68, A_))
            if kar:
                kx, ky, w = kar
                d.polygon([(kx, ky), (kx - w * 1.05, ky + 25), (kx - w * 0.5, ky + 34), (kx - w * 0.1, ky + 24), (kx + w * 0.45, ky + 42), (kx + w, ky + 28)],
                          fill=(120, 132, 168, A_))
        # şimşek (dağların önünde, adanın arkasında)
        f = 0.0
        for ts in simsek:
            u = tl - ts
            if 0 <= u < 0.4:
                f = max(f, (1 - u / 0.4) * (0.6 + 0.4 * (u < 0.08 or 0.16 < u < 0.22)))
                if u < 0.24:
                    bx = 900 - (int(ts * 7) % 3) * 280
                    sap = (0, 46, -20, 38, -34, 22, -10)
                    pts = [(bx + sap[j] + j * 10, tepe + 100 + j * (cy - 110 - tepe - 100) / 6) for j in range(7)]
                    g = 1 - u / 0.24
                    comp(fr, with_alpha(blob('#DDE6FF', 420, 0.5), a * g), bx - 210, tepe + 40)
                    d = ImageDraw.Draw(fr, 'RGBA')
                    d.line(pts, fill=(190, 210, 255, int(A_ * 0.5 * g)), width=22, joint='curve')
                    d.line(pts, fill=(255, 252, 230, int(A_ * g)), width=9, joint='curve')
                    d.line([pts[3], (pts[3][0] + 60, pts[3][1] + 50), (pts[3][0] + 52, pts[3][1] + 96)], fill=(255, 252, 230, int(A_ * g * 0.8)), width=5)
        # göl (fırtınalı)
        d.rectangle((0, cy, W, 1480), fill=(16, 40, 88, A_))
        d.rectangle((0, cy, W, cy + 40), fill=(24, 54, 108, A_))
        _akdamar_ada(d, ada_x, cy, ada_s, A_, gece=True)
        # dalgalar
        for r in range(6):
            yy = cy + 50 + r * 62
            h = 14 + 5 * r
            for k in range(9):
                xx = (k * 150 + r * 70 + tl * (46 + 12 * r)) % (W + 200) - 100
                yb = yy + 6 * math.sin(tl * 2.4 + k + r)
                w = 42 + 6 * r
                d.polygon([(xx - w, yb), (xx - 8, yb - h), (xx + 6, yb - h + 3), (xx + w, yb)], fill=(30, 70, 132, A_))
                d.line([(xx - 22, yb - h * 0.55), (xx - 8, yb - h), (xx + 10, yb - h + 4)], fill=(220, 236, 255, int(A_ * 0.55)), width=4)
        # başkeşiş ve sahte fener
        fxy = None
        if t_kesis is not None and tl > t_kesis:
            u = tl - t_kesis
            g = clamp(u / 0.35)
            x = kesis_x(tl)
            kb = cy - 6 - 3 * math.sin(tl * 3)
            fxy = kesis_fener(fr, x, kb, ks * (0.88 + 0.12 * eback(clamp(u / 0.4))), int(A_ * g), tl, a * g)
            d = ImageDraw.Draw(fr, 'RGBA')
            hx = fxy[0]
            for k in range(8):
                w = (40 + 8 * k + 10 * math.sin(tl * 4 + k)) * ada_s
                yy = cy + 22 + k * 34
                d.line([(hx - w, yy), (hx + w, yy)], fill=(255, 206, 110, int(130 * a * g * (1 - k / 9))), width=7)
        # yüzen genç: ışığın peşinden
        if yuzen is not None and tl > yuzen[0]:
            tb, x0, yy, s, yorgun = yuzen
            u = tl - tb

            def xs(t):
                return x0 + 0.8 * (kesis_x(max(0.0, t - 1.0)) - fx0)
            x = xs(tl)
            yon = 1 if xs(tl) - xs(tl - 0.08) >= -0.5 else -1
            yb = yy + yorgun * 12 * math.sin(tl * 3.4)
            _yuzen(fr, x, yb, s * (1 - 0.06 * yorgun), int(A_ * clamp(u / 0.35)), tl * (1 + 0.6 * yorgun), yon)
            d = ImageDraw.Draw(fr, 'RGBA')
            if yorgun > 0.3:
                for k in range(4):
                    q = (tl * 1.3 + k * 0.25) % 1.0
                    px = x + (k - 1.5) * 34 * s
                    py = yb - 40 * s - 30 * q * s
                    d.ellipse((px - 6 * s, py - 6 * s, px + 6 * s, py + 6 * s), fill=(220, 240, 255, int(A_ * (1 - q) * yorgun)))
        # yağmur
        for k in range(80):
            x = (k * 97 + tl * 260) % (W + 200) - 100
            y = tepe + (k * 131 + tl * 1100) % (1440 - tepe)
            d.line([(x, y), (x - 14, y + 42)], fill=(176, 196, 236, int(A_ * 0.32)), width=3)
        if f > 0:
            for k in range(60):
                y0 = tepe + 20 + k * 4
                d.rectangle((0, y0, W, y0 + 4), fill=(220, 230, 255, int(A_ * 0.18 * f * (k + 1) / 60)))
            d.rectangle((0, tepe + 260, W, 1480), fill=(220, 230, 255, int(A_ * 0.18 * f)))
    return Dyn(fn)
