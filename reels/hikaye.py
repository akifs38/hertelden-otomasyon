"""Anadolu Efsaneleri: mini hikâye dizisi çizimleri (karakterler yüzsüz/sembolik)."""
from videos4 import *
from videos4 import _a

DIZI = 'ANADOLU EFSANELERİ'
TEN = (226, 184, 146)


def kisi(d, x, base, s, govde, A_, tip='genc', kol=0.0, sac=(60, 40, 28)):
    """Basit, yüzsüz karakter. kol: 0 aşağı, 1 yukarı."""
    h = 210 * s
    d.line([(x - 18 * s, base - 70 * s), (x - 22 * s, base)], fill=(50, 40, 34, A_), width=max(3, int(14 * s)))
    d.line([(x + 18 * s, base - 70 * s), (x + 22 * s, base)], fill=(50, 40, 34, A_), width=max(3, int(14 * s)))
    d.polygon([(x - 34 * s, base - 70 * s), (x + 34 * s, base - 70 * s), (x + 26 * s, base - h + 50 * s),
               (x - 26 * s, base - h + 50 * s)], fill=govde + (A_,))
    ay = base - h + 70 * s
    for sg in (-1, 1):
        ex = x + sg * (46 * s + 20 * s * kol)
        ey = ay + (60 * s) * (1 - kol) - 70 * s * kol
        d.line([(x + sg * 26 * s, ay), (ex, ey)], fill=govde + (A_,), width=max(3, int(13 * s)))
        d.ellipse((ex - 7 * s, ey - 7 * s, ex + 7 * s, ey + 7 * s), fill=TEN + (A_,))
    hr = 28 * s
    hy = base - h + 18 * s
    d.ellipse((x - hr, hy - hr, x + hr, hy + hr), fill=TEN + (A_,))
    if tip == 'genc':
        d.pieslice((x - hr - 2, hy - hr - 4, x + hr + 2, hy + hr * 0.6), 180, 360, fill=sac + (A_,))
    elif tip == 'kral':
        d.polygon([(x - hr, hy - hr * 0.6), (x - hr, hy - hr * 1.6), (x - hr * 0.5, hy - hr * 1.1), (x, hy - hr * 1.8),
                   (x + hr * 0.5, hy - hr * 1.1), (x + hr, hy - hr * 1.6), (x + hr, hy - hr * 0.6)], fill=(240, 196, 60, A_))
    elif tip == 'vezir':
        d.rounded_rectangle((x - hr * 0.9, hy - hr * 2.4, x + hr * 0.9, hy - hr * 0.5), radius=int(10 * s), fill=(235, 235, 235, A_))
    elif tip == 'asker':
        d.pieslice((x - hr - 4, hy - hr - 8, x + hr + 4, hy + hr * 0.5), 180, 360, fill=(150, 150, 160, A_))
        d.line([(x + 60 * s, base), (x + 60 * s, base - h - 60 * s)], fill=(120, 90, 60, A_), width=max(3, int(6 * s)))
        d.polygon([(x + 50 * s, base - h - 60 * s), (x + 70 * s, base - h - 60 * s), (x + 60 * s, base - h - 95 * s)], fill=(190, 190, 200, A_))


def kasaba_dyn(t0=0.0, t_kisi=0.3, base=1180):
    def fn(fr, tl, dur):
        a = _a(tl, dur, t0)
        if a <= 0:
            return
        A_ = int(255 * a)
        d = ImageDraw.Draw(fr, 'RGBA')
        d.rectangle((0, base, W, base + 120), fill=(120, 92, 60, A_))
        for i, x in enumerate(range(-20, 1100, 150)):
            h = 160 + (i * 37) % 90
            d.rectangle((x, base - h, x + 130, base), fill=(214, 190, 150, A_), outline=(150, 120, 86, A_), width=3)
            d.rectangle((x + 30, base - h + 40, x + 60, base - h + 80), fill=(90, 70, 50, A_))
            if i % 3 == 1:
                d.pieslice((x + 15, base - h - 60, x + 115, base - h + 40), 180, 360, fill=(190, 160, 120, A_))
        d.rectangle((830, base - 380, 870, base - 160), fill=(205, 180, 140, A_))
        d.polygon([(826, base - 380), (874, base - 380), (850, base - 450)], fill=(160, 120, 80, A_))
        if tl > t_kisi:
            u = tl - t_kisi
            ak = int(255 * clamp(u / 0.3) * out_alpha(tl, dur))
            kisi(d, 540, base + 60, 2.0 * (0.85 + 0.15 * eback(u / 0.4)), (150, 90, 50), ak)
    return Dyn(fn)


def kuyu_dyn(adam_y=1, t_inis=None, t_ip_cek=None, t_isik=None, t_petek=None, t0=0.0, arkadas=False):
    """Kuyu kesiti. adam_y: 0 yukarıda, 1 dipte. t_inis: iple inme; t_ip_cek: ip yukarı çekilir; t_isik: duvarda ışık."""
    yer, dip = 840, 1400
    x0, x1 = 420, 660

    def fn(fr, tl, dur):
        a = _a(tl, dur, t0)
        if a <= 0:
            return
        A_ = int(255 * a)
        d = ImageDraw.Draw(fr, 'RGBA')
        d.rectangle((0, yer, W, 1480), fill=(92, 66, 44, A_))
        for k in range(40):
            rx = (k * 157) % W
            ry = yer + 40 + (k * 89) % 560
            if not (x0 - 20 < rx < x1 + 20):
                d.ellipse((rx - 10, ry - 7, rx + 10, ry + 7), fill=(110, 82, 56, A_))
        d.rectangle((0, yer - 24, W, yer), fill=(70, 130, 60, A_))
        d.rectangle((x0, yer - 24, x1, dip), fill=(18, 14, 12, A_))
        d.rectangle((x0 - 30, yer - 70, x0, yer), fill=(150, 140, 130, A_))
        d.rectangle((x1, yer - 70, x1 + 30, yer), fill=(150, 140, 130, A_))
        d.line([(x0 - 30, yer - 150), (x1 + 30, yer - 150)], fill=(120, 90, 60, A_), width=12)
        d.line([(x0 - 15, yer - 150), (x0 - 15, yer - 70)], fill=(120, 90, 60, A_), width=10)
        d.line([(x1 + 15, yer - 150), (x1 + 15, yer - 70)], fill=(120, 90, 60, A_), width=10)
        if t_petek is not None and tl > t_petek:
            ap = int(255 * clamp((tl - t_petek) / 0.4) * out_alpha(tl, dur))
            for i in range(7):
                hx = x0 + 30 + (i % 4) * 55 + (27 if i >= 4 else 0)
                hy = dip - 30 - (40 if i >= 4 else 0)
                pts = [(hx + 26 * math.cos(math.radians(60 * k + 30)), hy + 26 * math.sin(math.radians(60 * k + 30))) for k in range(6)]
                d.polygon(pts, fill=(236, 170, 40, ap), outline=(190, 120, 20, ap))
        if t_isik is not None and tl > t_isik:
            g = clamp((tl - t_isik) / 0.8) * a
            pul = 0.75 + 0.25 * math.sin(tl * 6)
            gl = blob('#FFE39A', 520, 0.8)
            comp(fr, with_alpha(gl, g * pul), x1 - 260, 1150 - 260)
            d.polygon([(x1 - 4, 1090), (x1 + 10, 1120), (x1 - 2, 1160), (x1 + 8, 1210), (x1 - 4, 1210), (x1 - 12, 1160),
                       (x1 - 6, 1120)], fill=(255, 240, 180, int(255 * g)))
        ay = dip
        if t_inis is not None:
            p = eo3(clamp((tl - t_inis) / 1.6))
            ay = yer + 60 + (dip - yer - 60) * p
        elif adam_y == 0:
            ay = yer + 60
        ust = yer - 150
        ip_alt = ay - 200
        if t_ip_cek is not None and tl > t_ip_cek:
            q = eo3(clamp((tl - t_ip_cek) / 1.0))
            ip_alt = ip_alt + (ust - ip_alt) * q
        d.line([(540, ust), (540, ip_alt)], fill=(200, 170, 110, A_), width=6)
        kisi(d, 540, ay, 0.95, (150, 90, 50), A_, kol=0.9 if t_isik is None or tl < t_isik else 0.4)
        if arkadas or (t_ip_cek is not None):
            for x, sg in ((280, 1), (800, -1)):
                kisi(d, x, yer - 24, 0.8, (90, 110, 150) if sg > 0 else (120, 80, 120), A_, kol=0.7)
    return Dyn(fn)


def hikaye_cta(dur, ac, soru, t_soru=0.0, t_follow=1.6, saat='12:30'):
    return Scene(dur, [A(soru, 640, t_soru, 112, ac, sfx='whoosh'),
                       El(pill(f'DEVAMI YARIN {saat}', ac, '#1A1A1A', 46, 36, 20), 540, 960, t_soru + 0.6, 'pop', sfx='pop'),
                       El(follow_btn(), 540, 1140, t_follow, 'pop', idle='pulse', sfx='pop'),
                       M('Kaçırmamak için takip et', 1260, t_follow + 0.3, 38)])


# ------------------------------------------------------------ Şahmeran sahneleri
def yilan(d, x, y, uzun, faz, renk, A_, kalin=16, yon=1):
    pts = []
    for k in range(22):
        u = k / 21
        pts.append((x + yon * u * uzun, y + math.sin(u * 7 + faz) * 18 * (1 - 0.5 * u)))
    for k, (px, py) in enumerate(pts):
        r = kalin * (1.0 - 0.6 * k / len(pts))
        d.ellipse((px - r, py - r, px + r, py + r), fill=renk + (A_,))
    hx, hy = pts[0]
    d.ellipse((hx - kalin * 1.3, hy - kalin, hx + kalin * 1.3, hy + kalin), fill=renk + (A_,))
    d.ellipse((hx - yon * 6 - 3, hy - 6, hx - yon * 6 + 3, hy), fill=(20, 20, 20, A_))


def bahce_dyn(t0=0.0, yilan_say=7, cy=1000):
    rng = random.Random(3)
    bitki = [(rng.uniform(40, 1040), rng.uniform(cy + 60, cy + 380), rng.uniform(30, 70),
              rng.choice([(240, 90, 160), (120, 220, 140), (250, 200, 80), (120, 170, 255)])) for _ in range(26)]
    yl = [(rng.uniform(80, 900), rng.uniform(cy + 120, cy + 420), rng.uniform(0, 6), rng.choice([1, -1]),
           rng.choice([(60, 150, 70), (200, 170, 40), (40, 120, 90)])) for _ in range(yilan_say)]

    def fn(fr, tl, dur):
        a = _a(tl, dur, t0)
        if a <= 0:
            return
        A_ = int(255 * a)
        d = ImageDraw.Draw(fr, 'RGBA')
        d.rectangle((0, cy, W, 1480), fill=(24, 46, 34, A_))
        d.ellipse((260, cy + 160, 820, cy + 300), fill=(60, 160, 190, int(A_ * 0.8)))
        for (x, y, r, c) in bitki:
            sw = 6 * math.sin(tl * 1.5 + x)
            d.line([(x, y + r), (x + sw, y - r * 0.4)], fill=(60, 120, 60, A_), width=5)
            d.ellipse((x + sw - r * 0.5, y - r, x + sw + r * 0.5, y), fill=c + (A_,))
        for (x, y, ph, yon, c) in yl:
            yilan(d, x + 30 * math.sin(tl * 0.8 + ph), y, 150, tl * 4 + ph, c, A_, 11, yon)
    return Dyn(fn)


def sahmeran_dyn(cx=540, cy=900, s=1.0, t0=0.0):
    """Belden yukarısı insan, aşağısı yılan; yüzsüz, taçlı (sembolik)."""
    def fn(fr, tl, dur):
        u = tl - t0
        if u <= 0:
            return
        a = clamp(u / 0.4) * out_alpha(tl, dur)
        A_ = int(255 * a)
        d = ImageDraw.Draw(fr, 'RGBA')
        sc = s * (0.85 + 0.15 * eo3(u / 0.6))
        # kuyruk
        pts = []
        for k in range(40):
            q = k / 39
            x = cx + math.sin(q * 5.5 + tl * 1.6) * 120 * sc * q + 260 * sc * q
            y = cy + 40 * sc + q * 380 * sc - (q ** 2) * 120 * sc
            pts.append((x, y))
        for k, (px, py) in enumerate(pts):
            r = (48 - 34 * k / 40) * sc
            d.ellipse((px - r, py - r, px + r, py + r), fill=(46, 140, 80, A_))
            if k % 3 == 0:
                d.ellipse((px - r * 0.45, py - r * 0.45, px + r * 0.45, py + r * 0.45), fill=(210, 180, 60, A_))
        # gövde (elbise)
        d.polygon([(cx - 60 * sc, cy + 60 * sc), (cx + 60 * sc, cy + 60 * sc), (cx + 44 * sc, cy - 150 * sc),
                   (cx - 44 * sc, cy - 150 * sc)], fill=(36, 110, 70, A_))
        d.polygon([(cx - 44 * sc, cy - 150 * sc), (cx + 44 * sc, cy - 150 * sc), (cx, cy - 60 * sc)], fill=(210, 180, 60, A_))
        for sg in (-1, 1):
            d.line([(cx + sg * 44 * sc, cy - 130 * sc), (cx + sg * 100 * sc, cy - 40 * sc)], fill=(36, 110, 70, A_),
                   width=max(4, int(20 * sc)))
            d.ellipse((cx + sg * 100 * sc - 10 * sc, cy - 50 * sc, cx + sg * 100 * sc + 10 * sc, cy - 30 * sc), fill=TEN + (A_,))
        # saç ve baş
        d.ellipse((cx - 62 * sc, cy - 260 * sc, cx + 62 * sc, cy - 120 * sc), fill=(30, 22, 18, A_))
        d.polygon([(cx - 62 * sc, cy - 200 * sc), (cx - 72 * sc, cy - 60 * sc), (cx - 30 * sc, cy - 140 * sc)], fill=(30, 22, 18, A_))
        d.polygon([(cx + 62 * sc, cy - 200 * sc), (cx + 72 * sc, cy - 60 * sc), (cx + 30 * sc, cy - 140 * sc)], fill=(30, 22, 18, A_))
        d.ellipse((cx - 44 * sc, cy - 240 * sc, cx + 44 * sc, cy - 150 * sc), fill=TEN + (A_,))
        # taç
        d.polygon([(cx - 50 * sc, cy - 238 * sc), (cx - 50 * sc, cy - 290 * sc), (cx - 25 * sc, cy - 262 * sc), (cx, cy - 305 * sc),
                   (cx + 25 * sc, cy - 262 * sc), (cx + 50 * sc, cy - 290 * sc), (cx + 50 * sc, cy - 238 * sc)], fill=(240, 196, 60, A_))
        pul = 0.6 + 0.4 * math.sin(tl * 4)
        d.ellipse((cx - 9 * sc, cy - 290 * sc, cx + 9 * sc, cy - 272 * sc), fill=(120, 230, 160, int(A_ * pul)))
    return Dyn(fn)


def hamam_dyn(t0=0.0, t_pul=None, base=1250):
    def fn(fr, tl, dur):
        a = _a(tl, dur, t0)
        if a <= 0:
            return
        A_ = int(255 * a)
        d = ImageDraw.Draw(fr, 'RGBA')
        d.rectangle((0, base, W, base + 200), fill=(120, 100, 80, A_))
        d.rectangle((180, base - 300, 900, base), fill=(214, 196, 168, A_))
        d.pieslice((300, base - 560, 780, base - 80), 180, 360, fill=(196, 178, 150, A_))
        for k in range(5):
            dx = 330 + k * 105
            d.ellipse((dx, base - 470 + abs(k - 2) * 30, dx + 22, base - 448 + abs(k - 2) * 30), fill=(250, 240, 200, A_))
        d.rectangle((480, base - 200, 600, base), fill=(110, 80, 60, A_))
        d.pieslice((480, base - 260, 600, base - 140), 180, 360, fill=(110, 80, 60, A_))
        for k in range(6):
            x = 300 + k * 100
            yy = base - 560 - ((tl * 60 + k * 50) % 260)
            al = int(A_ * 0.35 * (1 - ((tl * 60 + k * 50) % 260) / 260))
            d.ellipse((x - 40, yy - 30, x + 40, yy + 30), fill=(255, 255, 255, al))
        if t_pul is not None and tl > t_pul:
            u = tl - t_pul
            kisi(d, 860, base, 1.3, (150, 90, 50), int(255 * clamp(u / 0.3) * out_alpha(tl, dur)))
            for k in range(14):
                px = 840 + (k * 37) % 50
                py = base - 240 + (k * 53) % 120
                d.ellipse((px - 7, py - 5, px + 7, py + 5), fill=(70, 170, 90, int(255 * clamp((u - k * 0.05) / 0.2))))
    return Dyn(fn)


def saray_dyn(t0=0.0, t_vezir=None, base=1250):
    def fn(fr, tl, dur):
        a = _a(tl, dur, t0)
        if a <= 0:
            return
        A_ = int(255 * a)
        d = ImageDraw.Draw(fr, 'RGBA')
        d.rectangle((0, base, W, base + 200), fill=(90, 40, 40, A_))
        for x in (120, 960):
            d.rectangle((x - 30, base - 620, x + 30, base), fill=(200, 170, 110, A_))
        d.pieslice((90, base - 760, 990, base - 360), 180, 360, outline=(200, 170, 110, A_), width=30)
        d.rectangle((260, base - 150, 760, base - 80), fill=(150, 60, 60, A_))
        d.rectangle((260, base - 80, 290, base), fill=(110, 70, 40, A_))
        d.rectangle((730, base - 80, 760, base), fill=(110, 70, 40, A_))
        d.ellipse((270, base - 200, 380, base - 130), fill=(240, 230, 210, A_))
        # yatan padişah (yüzsüz)
        d.ellipse((300, base - 215, 360, base - 160), fill=TEN + (A_,))
        d.polygon([(304, base - 205), (304, base - 245), (318, base - 225), (330, base - 250), (342, base - 225), (356, base - 245),
                   (356, base - 205)], fill=(240, 196, 60, A_))
        d.rounded_rectangle((360, base - 190, 740, base - 140), radius=20, fill=(200, 160, 90, A_))
        zz = font(ANTON, 60)
        for k in range(3):
            ph = (tl * 0.8 + k * 0.33) % 1
            atext(fr, (380 + ph * 80 + k * 10, base - 260 - ph * 160), 'z', zz, (255, 255, 255, int(A_ * (1 - ph))))
        if t_vezir is not None and tl > t_vezir:
            kisi(d, 860, base, 1.5, (40, 30, 60), int(255 * clamp((tl - t_vezir) / 0.3) * out_alpha(tl, dur)), tip='vezir')
    return Dyn(fn)


def kazan_dyn(t0=0.0, t_kase=None, base=1260, ac='#7CE0A0'):
    col = hexc(ac)

    def fn(fr, tl, dur):
        a = _a(tl, dur, t0)
        if a <= 0:
            return
        A_ = int(255 * a)
        d = ImageDraw.Draw(fr, 'RGBA')
        for k in range(7):
            fx = 380 + k * 50
            fh = 70 + 30 * math.sin(tl * 9 + k)
            d.polygon([(fx - 26, base), (fx + 26, base), (fx, base - fh)], fill=(255, 150 - k * 8, 40, A_))
        d.chord((300, base - 420, 780, base - 60), 0, 180, fill=(50, 50, 56, A_))
        d.rectangle((300, base - 250, 780, base - 230), fill=(70, 70, 78, A_))
        d.ellipse((310, base - 270, 770, base - 210), fill=(80, 160, 110, A_))
        for k in range(5):
            bx = 360 + (k * 97) % 380
            r = 10 + 8 * abs(math.sin(tl * 3 + k))
            d.ellipse((bx - r, base - 250 - r, bx + r, base - 250 + r), fill=(150, 220, 170, A_))
        for k in range(4):
            yy = base - 300 - ((tl * 70 + k * 70) % 260)
            al = int(A_ * 0.3 * (1 - ((tl * 70 + k * 70) % 260) / 260))
            d.ellipse((440 + k * 50 - 40, yy - 30, 440 + k * 50 + 40, yy + 30), fill=(255, 255, 255, al))
        if t_kase is not None:
            f = font(ANTON, 54)
            for i, (x, lab) in enumerate([(190, '1'), (540, '2'), (890, '3')]):
                u = tl - (t_kase + i * 0.5)
                if u <= 0:
                    continue
                ak = int(255 * clamp(u / 0.25) * out_alpha(tl, dur))
                y = base - 620
                d.chord((x - 90, y - 60, x + 90, y + 80), 0, 180, fill=(200, 170, 120, ak))
                d.ellipse((x - 90, y - 10, x + 90, y + 30), fill=(80, 160, 110, ak))
                atext(fr, (x - f.getlength(lab) / 2, y - 120), lab, f, (col[0], col[1], col[2], ak))
    return Dyn(fn)


def tablo_dyn(t0=0.0, cy=820):
    def fn(fr, tl, dur):
        a = _a(tl, dur, t0)
        if a <= 0:
            return
        A_ = int(255 * a)
        d = ImageDraw.Draw(fr, 'RGBA')
        d.rectangle((0, 420, W, 1250), fill=(196, 170, 130, A_))
        for r in range(9):
            for c in range(6):
                ox = (c * 190 + (95 if r % 2 else 0)) - 40
                d.rectangle((ox, 420 + r * 90, ox + 180, 420 + r * 90 + 84), outline=(170, 144, 106, A_), width=4)
        d.rectangle((250, cy - 340, 830, cy + 340), fill=(150, 100, 40, A_))
        d.rectangle((280, cy - 310, 800, cy + 310), fill=(250, 235, 200, A_))
    inner = sahmeran_dyn(470, cy + 70, 0.75, t0 + 0.2)

    def fn2(fr, tl, dur):
        fn(fr, tl, dur)
        inner.fn(fr, tl, dur)
    return Dyn(fn2)
