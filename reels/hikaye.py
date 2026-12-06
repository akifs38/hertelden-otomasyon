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
