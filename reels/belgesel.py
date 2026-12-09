"""Plaka Plaka Türkiye 2. sürüm ("belgesel" biçimi).

Eski biçimden farkları (araştırma özeti README'de):
- Gerçek fotoğraflar (Wikimedia Commons, serbest lisans) tam ekran; her çekimde hedefli yavaş zoom/kaydırma.
- Açılışta Türkiye haritasından ile "uçuş", plakanın damga gibi inmesi; kapanışta yarınki il.
- Her 1,5–3 sn'de görüntü değişir: uzun çekimler otomatik olarak yakın plana kesilir.
- Kelime kelime altyazı (sesi kapalı izleyenler için), aktif kelime vurgulu.
- Geçişler sert kesme; "fış fış" efekt yok. Müzik sakin bir yatak, sesin ~20 dB altında.

Bölüm dosyası: `from belgesel import *`, BOLUM sözlüğünde bicim='belgesel' ve vuruslar=[Vurus(...), ...].
Örnek: bolumler/2026-12-10_1800_il07_antalya.py ve sablon/ornek_bolum.py
"""
import functools, json, math, os, random, re, subprocess, wave
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageChops
from engine import (W, H, FPS, ANTON, POPB, POPM, HANDLE, font, hexc, clamp, eo3, eback, comp, add_shadow,
                    with_alpha, text_img, logo)

KOK = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
VERI = os.path.join(KOK, 'veri', 'turkiye.json')
SR = 44100
ILLER = {}  # plaka -> görünen ad (harita verisinden; bölüm dosyası isterse ezer)


# ================================================================== bölüm tarifi
class Foto:
    """Commons fotoğrafı. odak: (x, y) 0-1 arası, kameranın yaklaştığı nokta. zoom: (başlangıç, bitiş).
    kel: bu çekim, vuruştaki bu kelime söylenince başlar. bant=True: geniş panoramayı kırpmadan göster."""

    def __init__(self, dosya, odak=(0.5, 0.5), zoom=(1.0, 1.10), kel=None, bant=False, kayma=(0.0, 0.0)):
        self.dosya, self.odak, self.zoom, self.kel, self.bant, self.kayma = dosya, odak, zoom, kel, bant, kayma


class Konum:
    """İl haritasında bir noktaya iğne düşer (ör. Demre). enlem/boylam ondalık derece."""

    def __init__(self, ad, enlem, boylam, kel=None):
        self.ad, self.enlem, self.boylam, self.kel = ad, enlem, boylam, kel


class Sayi:
    """Büyük sayı kartı. deger sayıysa sayarak gelir (onek/sonek ile), yazi verilirse olduğu gibi yazılır."""

    def __init__(self, deger=None, etiket='', kel=None, onek='', sonek='', yazi=None, ayrac='.'):
        self.deger, self.etiket, self.kel, self.onek, self.sonek, self.yazi, self.ayrac = deger, etiket, kel, onek, sonek, yazi, ayrac


class Vurus:
    """Videonun bir bölümü: bir ya da iki cümle seslendirme + görseller.
    kanca: açılış yazısı (satır listesi, *vurgulu*). baslik: bilgi başlığı (ör. 'DENİZE DÖKÜLEN ŞELALE').
    harita=True: Türkiye haritasından ile uçuş + plaka. kapanis=True: yarınki il haritası."""

    def __init__(self, metin, gorsel=(), baslik=None, kanca=None, sayi=None, harita=False, kapanis=False, altyazi=None,
                 kanca_y=960):
        self.metin, self.gorsel, self.baslik, self.kanca, self.sayi = metin, list(gorsel), baslik, kanca, sayi
        self.kanca_y = kanca_y
        self.harita, self.kapanis = harita, kapanis
        self.altyazi = (not kanca and not harita) if altyazi is None else altyazi


# ================================================================== yazı yardımcıları
def buyuk(s):
    return s.replace('i', 'İ').replace('ı', 'I').upper()


def kucuk(s):
    return s.replace('İ', 'i').replace('I', 'ı').lower()


SESLI = set('aeıioöuüâîûAEIİOÖUÜÂÎÛ')


def hece(k):
    n = sum(c in SESLI for c in k) + 2 * sum(c.isdigit() for c in k)
    return max(1, n)


def _yalin(k):
    return re.sub(r"[^\wçğıöşüâîû']", '', kucuk(k))


# ================================================================== kelime zamanları
def kelime_zamanlari(metin, x, sr=SR):
    """Seslendirmedeki her kelimenin (baş, son) anını tahmin eder.
    Noktalama işaretlerini sesteki duraklarla eşler, aradaki kelimeleri hece sayısına göre paylaştırır."""
    kel = metin.split()
    if len(x) == 0 or not kel:
        return [(k, 0.0, 0.0) for k in kel]
    win = int(0.02 * sr)
    env = np.sqrt(np.convolve(x ** 2, np.ones(win) / win, 'same'))
    esik = env.max() * 0.07
    ses_var = env > esik
    idx = np.where(ses_var)[0]
    t0, t1 = idx[0] / sr, idx[-1] / sr
    # sessiz aralıklar (en az 70 ms)
    bosluk, i, n = [], 0, len(ses_var)
    while i < n:
        if not ses_var[i]:
            j = i
            while j < n and not ses_var[j]:
                j += 1
            a, b = i / sr, j / sr
            if b - a >= 0.07 and a > t0 + 0.05 and b < t1 - 0.05:
                bosluk.append((a, b))
            i = j
        else:
            i += 1
    agirlik = [hece(k) + 0.6 for k in kel]
    kirilma = [i for i, k in enumerate(kel[:-1]) if re.search(r'[,.;:!?…—]$', k)]
    toplam_a = sum(agirlik)
    kullanilan, sinir = set(), []  # (kelime indeksi, boşluk başı, boşluk sonu)
    for ki in kirilma:
        beklenen = t0 + (t1 - t0) * sum(agirlik[:ki + 1]) / toplam_a
        alt = sinir[-1][2] if sinir else t0
        aday = [(abs((a + b) / 2 - beklenen), j, a, b) for j, (a, b) in enumerate(bosluk)
                if j not in kullanilan and a >= alt and abs((a + b) / 2 - beklenen) < 0.9]
        if aday:
            _, j, a, b = min(aday)
            kullanilan.add(j)
            sinir.append((ki, a, b))
    # parçalara böl
    out = []
    bas_i, bas_t = 0, t0
    for ki, a, b in sinir + [(len(kel) - 1, t1, t1)]:
        parca = list(range(bas_i, ki + 1))
        sure = max(0.05, a - bas_t)
        tw = sum(agirlik[j] for j in parca)
        t = bas_t
        for j in parca:
            d = sure * agirlik[j] / tw
            out.append((kel[j], t, t + d))
            t += d
        bas_i, bas_t = ki + 1, b
    return out


def sessizlik_kisalt(x, en_fazla=0.30, sr=SR):
    """Cümle içindeki 0,30 sn'den uzun durakları 0,30 sn'ye indirir (tempo; ses hızlandırılmadan)."""
    if len(x) < sr:
        return x
    win = int(0.02 * sr)
    env = np.sqrt(np.convolve(x ** 2, np.ones(win) / win, 'same'))
    sessiz = env < env.max() * 0.04
    parca, i, n, son = [], 0, len(x), 0
    lim = int(en_fazla * sr)
    while i < n:
        if sessiz[i]:
            j = i
            while j < n and sessiz[j]:
                j += 1
            if j - i > lim and i > 0 and j < n:
                yarim = lim // 2
                parca.append(x[son:i + yarim])
                son = j - yarim
            i = j
        else:
            i += 1
    parca.append(x[son:])
    return np.concatenate(parca)


# ================================================================== harita
@functools.lru_cache(None)
def harita_veri():
    d = json.load(open(VERI, encoding='utf-8'))
    il = {}
    for k, v in d['il'].items():
        halka = [np.array(r, float).reshape(-1, 2) for r in v['p']]
        il[k] = {'ad': v['ad'], 'p': halka, 'm': tuple(v['m']), 'b': v['b'],
                 'k': [(h[:, 0].min(), h[:, 1].min(), h[:, 0].max(), h[:, 1].max()) for h in halka]}
    komsu = [np.array(r, float).reshape(-1, 2) for r in d['komsu']]
    gol = [np.array(r, float).reshape(-1, 2) for r in d['gol']]
    return il, komsu, gol


def izdus(enlem, boylam):
    kx = math.cos(math.radians(39.0)) * 111.32
    return (boylam - 35.0) * kx * 10, -(enlem - 39.0) * 110.57 * 10


def kam_tr(gen=1010, cy=900):
    il, _, _ = harita_veri()
    xs = [b for v in il.values() for b in (v['b'][0], v['b'][2])]
    ys = [b for v in il.values() for b in (v['b'][1], v['b'][3])]
    s = gen / (max(xs) - min(xs))
    return ((max(xs) + min(xs)) / 2, (max(ys) + min(ys)) / 2, s, cy)


def kam_il(kod, gen=800, boy=720, cy=880):
    il, _, _ = harita_veri()
    b = il[kod]['b']
    s = min(gen / max(1, b[2] - b[0]), boy / max(1, b[3] - b[1]))
    return ((b[0] + b[2]) / 2, (b[1] + b[3]) / 2, s, cy)


def kam_ara(a, b, p):
    """Kamera geçişi: ölçek logaritmik, merkez ölçekle uyumlu ilerler (uçuş hissi)."""
    la, lb = math.log(a[2]), math.log(b[2])
    s = math.exp(la + (lb - la) * p)
    q = 0 if abs(lb - la) < 1e-6 else (math.log(s) - la) / (lb - la)
    return (a[0] + (b[0] - a[0]) * q, a[1] + (b[1] - a[1]) * q, s, a[3] + (b[3] - a[3]) * p)


@functools.lru_cache(None)
def _deniz(ss):
    y = np.linspace(0, 1, H * ss)[:, None, None]
    a, b = np.array([10, 22, 40], float), np.array([6, 12, 24], float)
    arr = (a * (1 - y) + b * y).repeat(W * ss, 1)
    return Image.fromarray(arr.astype(np.uint8), 'RGB')


def harita_ciz(kam, kod, ac, tamam=(), sonraki=None, vurgu=1.0, ss=2, t=0.0, karart=0.0, tamam_guc=None, parilti=None):
    """Haritayı kamera konumuna göre çizer. tamam: daha önce işlenmiş iller (soluk vurgulu)."""
    il, komsu, gol = harita_veri()
    cx, cy, s, ey = kam
    im = _deniz(ss).copy()
    d = ImageDraw.Draw(im)
    ox, oy = W / 2 * ss, ey * ss

    def ekran(arr):
        p = (arr - (cx, cy)) * s * ss + (ox, oy)
        return [tuple(r) for r in p]

    def gorunur(k):
        x0, y0 = (k[0] - cx) * s + W / 2, (k[1] - cy) * s + ey
        x1, y1 = (k[2] - cx) * s + W / 2, (k[3] - cy) * s + ey
        return x1 > -50 and x0 < W + 50 and y1 > -50 and y0 < H + 50

    for h in komsu:
        k = (h[:, 0].min(), h[:, 1].min(), h[:, 0].max(), h[:, 1].max())
        if gorunur(k) and len(h) > 2:
            d.polygon(ekran(h), fill=(26, 34, 48))
    acr = hexc(ac)
    if tamam_guc is None:  # Türkiye geneli görünümde belirgin, il yakın planında kaybolur
        s_tr = kam_tr()[2]
        tamam_guc = 0.42 * clamp(1 - (s / s_tr - 1) / 1.5)
    sinir_w = max(1, int(round(1.6 * ss * min(1.0, 0.45 + s * 0.5))))
    for kk, v in il.items():
        if kk == kod:
            renk = tuple(int(c * vurgu + b * (1 - vurgu)) for c, b in zip(acr[:3], (52, 66, 90)))
        elif kk in tamam and tamam_guc > 0.01:
            renk = tuple(int(c * tamam_guc + b * (1 - tamam_guc)) for c, b in zip(acr[:3], (46, 58, 80)))
        else:
            renk = (46, 58, 80)
        for h, k in zip(v['p'], v['k']):
            if gorunur(k):
                d.polygon(ekran(h), fill=renk, outline=(98, 116, 148), width=sinir_w)
    for h in gol:
        d.polygon(ekran(h), fill=(14, 28, 50))
    if sonraki and sonraki in il:
        nab = 0.5 + 0.5 * math.sin(t * 6.0)
        for h, k in zip(il[sonraki]['p'], il[sonraki]['k']):
            if gorunur(k):
                d.polygon(ekran(h), fill=(int(70 + 90 * nab), int(84 + 90 * nab), int(110 + 90 * nab)),
                          outline=(255, 255, 255), width=3 * ss)
    if kod in il:  # vurgulu ilin kenarı
        for h, k in zip(il[kod]['p'], il[kod]['k']):
            if gorunur(k):
                d.line(ekran(h) + ekran(h[:1]), fill=(255, 255, 255, 255), width=int(2.5 * ss), joint='curve')
    im = im.reduce(ss) if ss > 1 else im
    # parıltı
    parilti = vurgu if parilti is None else parilti
    if kod in il and parilti > 0.05:
        k4 = 4
        m = Image.new('L', (W // k4, H // k4), 0)
        dm = ImageDraw.Draw(m)
        for h in il[kod]['p']:
            p = ((h - (cx, cy)) * s + (W / 2, ey)) / k4
            if len(p) > 2:
                dm.polygon([tuple(r) for r in p], fill=255)
        m = m.filter(ImageFilter.GaussianBlur(7)).resize((W, H), Image.BILINEAR)
        renk = Image.new('RGB', (W, H), acr[:3])
        im = ImageChops.add(im, ImageChops.multiply(renk, Image.merge('RGB', [m.point(lambda v: int(v * 0.55 * parilti))] * 3)))
    if karart > 0:
        im = Image.blend(im, Image.new('RGB', im.size, (0, 0, 0)), karart)
    return im


def il_ekran(kod, kam):
    il, _, _ = harita_veri()
    cx, cy, s, ey = kam
    mx, my = il[kod]['m']
    return (mx - cx) * s + W / 2, (my - cy) * s + ey


# ================================================================== parçalar (sprite)
@functools.lru_cache(None)
def plaka_img(kod, ad, gen=600):
    h = int(gen * 0.23)
    im = Image.new('RGBA', (gen, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, gen - 1, h - 1), radius=int(h * 0.13), fill=(250, 250, 250, 255), outline=(18, 18, 18, 255),
                        width=max(4, h // 24))
    sw = int(h * 0.55)
    d.rounded_rectangle((h // 22, h // 22, h // 22 + sw, h - h // 22 - 1), radius=int(h * 0.09), fill=(24, 62, 170, 255))
    f = font(POPB, int(h * 0.24))
    d.text((h // 22 + sw / 2 - f.getlength('TR') / 2, h * 0.58), 'TR', font=f, fill=(255, 255, 255, 255))
    t = f'{kod} {buyuk(ad)}'
    size = int(h * 0.72)
    while font(ANTON, size).getlength(t) > gen - sw - 70:
        size -= 2
    fa = font(ANTON, size)
    l, tt, r, b = fa.getbbox(t)
    x0 = sw + (gen - sw - (r - l)) / 2 - l
    d.text((x0, (h - (b + tt)) / 2), t, font=fa, fill=(18, 18, 18, 255))
    return add_shadow(im, blur=16, off=10, op=0.55)


@functools.lru_cache(None)
def igne_img(ac, boy=96):
    k = 3
    w, h = boy * k, int(boy * 1.35) * k
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    r = w / 2 - 4 * k
    o = 5 * k
    d.ellipse((w / 2 - r - o, 4 * k - o, w / 2 + r + o, 4 * k + 2 * r + o), fill=(255, 255, 255, 255))
    d.polygon([(w / 2 - r * 0.7 - o, 4 * k + r * 1.55), (w / 2 + r * 0.7 + o, 4 * k + r * 1.55), (w / 2, h)], fill=(255, 255, 255, 255))
    d.ellipse((w / 2 - r, 4 * k, w / 2 + r, 4 * k + 2 * r), fill=hexc(ac))
    d.polygon([(w / 2 - r * 0.62, 4 * k + r * 1.6), (w / 2 + r * 0.62, 4 * k + r * 1.6), (w / 2, h - 2 * k - o)], fill=hexc(ac))
    d.ellipse((w / 2 - r * 0.38, 4 * k + r * 0.62, w / 2 + r * 0.38, 4 * k + r * 1.38), fill=(255, 255, 255, 255))
    im = im.resize((boy, int(boy * 1.35)), Image.LANCZOS)
    return add_shadow(im, blur=8, off=6, op=0.5)


@functools.lru_cache(None)
def hap(metin, fg='#FFFFFF', bg=(12, 14, 22, 200), boyut=44, fpath=POPB, padx=28, pady=14):
    f = font(fpath, boyut)
    l, t, r, b = f.getbbox(metin)
    w, h = int(r - l + padx * 2), int(b - t + pady * 2)
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, w - 1, h - 1), radius=h // 2, fill=bg if isinstance(bg, tuple) else hexc(bg))
    d.text((padx - l, pady - t), metin, font=f, fill=hexc(fg))
    return add_shadow(im, blur=10, off=5, op=0.45)


@functools.lru_cache(None)
def baslik_img(no, metin, ac):
    """Bilgi başlığı: renkli daire içinde numara + koyu hap içinde başlık."""
    f = font(ANTON, 58)
    t = buyuk(metin)
    while f.getlength(t) > 760 and f.size > 34:
        f = font(ANTON, f.size - 2)
    l, tt, r, b = f.getbbox(t)
    hh = 96
    dw = hh
    w = int(dw + 18 + (r - l) + 40)
    im = Image.new('RGBA', (w, hh), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((dw // 2, 4, w - 1, hh - 5), radius=(hh - 9) // 2, fill=(10, 12, 20, 205))
    d.ellipse((0, 0, dw - 1, hh - 1), fill=hexc(ac))
    if no:
        fn = font(ANTON, 60)
        nl, nt, nr, nb = fn.getbbox(str(no))
        d.text((dw / 2 - (nr + nl) / 2, hh / 2 - (nb + nt) / 2), str(no), font=fn, fill=(16, 16, 20, 255))
    d.text((dw + 18 - l, hh / 2 - (b + tt) / 2), t, font=f, fill=(255, 255, 255, 255))
    return add_shadow(im, blur=12, off=6, op=0.5)


@functools.lru_cache(None)
def _skrim():
    """Okunurluk için üstte ve altyazı bölgesinde yumuşak karartma + kenar gölgesi."""
    y = np.linspace(0, 1, H)[:, None]
    x = np.linspace(-1, 1, W)[None, :]
    ust = np.clip((0.26 - y) / 0.26, 0, 1) ** 1.6 * 0.62
    alt = np.clip((y - 0.42) / 0.36, 0, 1) ** 1.3 * 0.62
    vin = np.clip(np.sqrt(x ** 2 * 0.6 + ((y - 0.5) * 2) ** 2 * 0.35) - 0.55, 0, 1) * 0.55
    a = np.clip(ust + alt + vin, 0, 0.8)
    arr = np.zeros((H, W, 4), np.uint8)
    arr[..., 3] = (a * 255).astype(np.uint8)
    return Image.fromarray(arr, 'RGBA')


# ================================================================== fotoğraf çekimi
_FOTO = {}


def foto_yukle(yol, hedef_boy=int(H * 1.45)):
    if yol in _FOTO:
        return _FOTO[yol]
    im = Image.open(yol).convert('RGB')
    w, h = im.size
    # kapsayan kırpmanın yüksekliği hedef_boy olacak şekilde ölçekle (gereksiz büyük resmi küçült)
    ch = h if w / h > W / H else w * H / W
    s = hedef_boy / ch
    if s < 1:
        im = im.resize((max(1, round(w * s)), max(1, round(h * s))), Image.LANCZOS)
    from PIL import ImageEnhance
    im = ImageEnhance.Color(im).enhance(1.08)
    im = ImageEnhance.Contrast(im).enhance(1.05)
    _FOTO[yol] = im
    return im


def yer_tutucu(ad, ac):
    """Fotoğraf indirilemezse (ör. çevrimdışı deneme) kullanılan sade görsel."""
    k = re.sub(r'\W', '_', ad)[:40]
    yol = os.path.join(KOK, '.gecici', f'yer_{k}.jpg')
    if not os.path.exists(yol):
        os.makedirs(os.path.dirname(yol), exist_ok=True)
        rng = np.random.default_rng(abs(hash(ad)) % 1000)
        g = np.linspace(0, 1, 2400)[:, None, None]
        c1, c2 = np.array(hexc(ac)[:3]) * 0.55, np.array([30, 40, 60])
        arr = (c1 * (1 - g) + c2 * g).repeat(1600, 1) + rng.normal(0, 6, (2400, 1600, 1))
        im = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8), 'RGB')
        d = ImageDraw.Draw(im)
        for i in range(0, 2400, 120):
            d.line([(0, i), (1600, i + 300)], fill=(255, 255, 255), width=2)
        f = font(POPB, 60)
        d.text((80, 1100), 'FOTO: ' + ad[5:60], font=f, fill=(255, 255, 255))
        im.save(yol, quality=85)
    return yol


class FotoCekim:
    def __init__(self, foto, yol, t0, dur, zoom=None, odak=None):
        self.f, self.yol, self.t0, self.dur = foto, yol, t0, dur
        self.zoom = zoom or foto.zoom
        self.odak = odak or foto.odak

    def ciz(self, u):
        im = foto_yukle(self.yol)
        w, h = im.size
        p = clamp(u / max(0.1, self.dur))
        p = 1 - (1 - p) ** 1.5
        if self.f.bant:
            return self._bant(im, p)
        if w / h > W / H:
            ch, cw = h, h * W / H
        else:
            cw, ch = w, w * H / W
        z = self.zoom[0] + (self.zoom[1] - self.zoom[0]) * p
        bw, bh = cw / z, ch / z
        fx = self.odak[0] + self.f.kayma[0] * (p - 0.5)
        fy = self.odak[1] + self.f.kayma[1] * (p - 0.5)
        x0 = min(max(0.0, fx * w - bw / 2), w - bw)
        y0 = min(max(0.0, fy * h - bh / 2), h - bh)
        return im.resize((W, H), Image.BICUBIC, box=(x0, y0, x0 + bw, y0 + bh))

    def _bant(self, im, p):
        w, h = im.size
        key = ('bant', self.yol)
        if key not in _FOTO:
            ch, cw = (h, h * W / H) if w / h > W / H else (w * H / W, w)
            x0, y0 = (w - cw) / 2, (h - ch) / 2
            bg = im.resize((W // 4, H // 4), Image.BILINEAR, box=(x0, y0, x0 + cw, y0 + ch))
            bg = bg.filter(ImageFilter.GaussianBlur(10)).resize((W, H), Image.BICUBIC)
            _FOTO[key] = Image.blend(bg, Image.new('RGB', (W, H), (0, 0, 0)), 0.45)
        fr = _FOTO[key].copy()
        z = 1.0 + 0.06 * p
        gw = W * z
        gh = gw * h / w
        sm = im.resize((int(gw), int(gh)), Image.BICUBIC)
        fr.paste(sm, (int((W - gw) / 2), int(860 - gh / 2)))
        return fr


class HaritaGiris:
    """Türkiye'den ile uçuş. t_plaka: plakanın indiği an."""

    def __init__(self, kod, ac, t0, dur, tamam):
        self.kod, self.ac, self.t0, self.dur, self.tamam = kod, ac, t0, dur, tamam
        self.a, self.b = kam_tr(), kam_il(kod)

    def ciz(self, u):
        p = clamp((u - 0.15) / 1.35)
        p = p * p * (3 - 2 * p)
        kam = kam_ara(self.a, self.b, p)
        vurgu = clamp(u / 0.35)
        return harita_ciz(kam, self.kod, self.ac, self.tamam, vurgu=vurgu, t=u)


class KonumCekim:
    def __init__(self, konum, kod, ac, t0, dur, tamam):
        self.k, self.kod, self.ac, self.t0, self.dur, self.tamam = konum, kod, ac, t0, dur, tamam
        cx, cy, s, ey = kam_il(kod)
        px, py = izdus(konum.enlem, konum.boylam)
        self.a = (cx, cy, s, ey)
        self.b = (cx + (px - cx) * 0.35, cy + (py - cy) * 0.35, s * 1.25, ey)
        self.p = (px, py)

    def ciz(self, u):
        p = eo3(clamp(u / max(0.5, self.dur)))
        kam = kam_ara(self.a, self.b, p)
        fr = harita_ciz(kam, self.kod, self.ac, (), vurgu=0.38, parilti=0.5, t=u).convert('RGBA')
        cx, cy, s, ey = kam
        x, y = (self.p[0] - cx) * s + W / 2, (self.p[1] - cy) * s + ey
        q = u - 0.12
        if q > 0:
            r0 = 8
            ImageDraw.Draw(fr, 'RGBA').ellipse((x - r0, y - r0 * 0.6, x + r0, y + r0 * 0.6), fill=(255, 255, 255, 230))
            # nabız halkası
            d = ImageDraw.Draw(fr, 'RGBA')
            for k in range(2):
                ph = ((q * 1.2 + k * 0.5) % 1.0)
                r = 20 + 90 * ph
                d.ellipse((x - r, y - r * 0.5, x + r, y + r * 0.5), outline=(255, 255, 255, int(200 * (1 - ph))), width=4)
            ig = igne_img(self.ac)
            dy = -260 * (1 - eback(clamp(q / 0.45), 1.4))
            comp(fr, ig, x - ig.width / 2, y - ig.height + 8 + dy)
            if q > 0.3:
                hp = hap(buyuk(self.k.ad), boyut=50)
                a = clamp((q - 0.3) / 0.2)
                comp(fr, with_alpha(hp, a), min(W - hp.width - 40, max(40, x - hp.width / 2)), y - ig.height - hp.height - 14)
        return fr.convert('RGB')


class HaritaKapanis:
    def __init__(self, kod, sonraki, ac, t0, dur, tamam):
        self.kod, self.sonraki, self.ac, self.t0, self.dur, self.tamam = kod, sonraki, ac, t0, dur, tamam
        self.kam = kam_tr(cy=860)
        self.kam2 = (self.kam[0], self.kam[1], self.kam[2] * 1.05, self.kam[3])

    def ciz(self, u):
        kam = kam_ara(self.kam, self.kam2, clamp(u / max(1, self.dur)))
        return harita_ciz(kam, self.kod, self.ac, set(self.tamam) | {self.kod}, sonraki=self.sonraki, t=u, vurgu=0.75)


# ================================================================== video
class Belgesel:
    def __init__(self, b, sesler, yollar):
        """b: BOLUM sözlüğü, sesler: her vuruşun ses dizisi, yollar: Commons adı -> yerel jpg."""
        self.b = b
        self.v = b['vuruslar']
        self.ac = b.get('renk', '#FFB547')
        self.kod = b['plaka']
        self.ad = b.get('il') or harita_veri()[0][self.kod]['ad']
        self.sonraki = b.get('sonraki')
        n = int(self.kod)
        self.tamam = {f'{i:02d}' for i in range(1, n)}
        self.sesler = [sessizlik_kisalt(x) for x in sesler]
        self.yollar = yollar
        self._zaman()

    # ---------------------------------------------------------- zaman planı
    def _zaman(self):
        self.d, self.bas, self.kel = [], [], []
        for i, (v, x) in enumerate(zip(self.v, self.sesler)):
            bas = 0.06 if i == 0 else 0.10
            konusma = len(x) / SR
            son = 0.22 if i == 0 else 0.30
            if v.kapanis:
                son += 1.0
            d = round((bas + konusma + son) * FPS) / FPS
            self.d.append(d)
            self.bas.append(bas)
            self.kel.append([(k, a + bas, b + bas) for k, a, b in kelime_zamanlari(v.metin, x)])
        self.t_bas = [sum(self.d[:i]) for i in range(len(self.d))]
        self.toplam = sum(self.d)
        self.cekim = [self._cekimler(i) for i in range(len(self.v))]

    def an(self, i, kelime, kayma=-0.08):
        """i. vuruşta kelimenin söylendiği an (vuruş içi saniye)."""
        hedef = [_yalin(k) for k in kelime.split()]
        ks = self.kel[i]
        for j in range(len(ks)):
            if all(j + m < len(ks) and _yalin(ks[j + m][0]).startswith(h) for m, h in enumerate(hedef)):
                return max(0.0, ks[j][1] + kayma)
        print(f'UYARI: "{kelime}" {i}. vuruşta bulunamadı; vuruş başı kullanıldı.')
        return 0.0

    def _cekimler(self, i):
        v, d = self.v[i], self.d[i]
        if v.harita:
            # uçuş + plaka; görsel verilmişse plaka indikten sonra fotoğrafa geçilir
            if not v.gorsel:
                return [HaritaGiris(self.kod, self.ac, 0.0, d, self.tamam)]
            g0 = v.gorsel[0]
            t1 = self.an(i, g0.kel, -0.05) if getattr(g0, 'kel', None) else d * 0.6
            t1 = max(t1, self._t_plaka(i) + 0.9)
            out = [HaritaGiris(self.kod, self.ac, 0.0, t1, self.tamam)]
            for k, it in enumerate(v.gorsel):
                a = t1 + (d - t1) * k / len(v.gorsel)
                out += self._parcala(it, a, (d - t1) / len(v.gorsel))
            return out
        if v.kapanis:
            sonraki = self.sonraki[0] if self.sonraki else None
            if not v.gorsel:
                return [HaritaKapanis(self.kod, sonraki, self.ac, 0.0, d, self.tamam)]
            # önce fotoğraf(lar), "yarın" denince yarınki ilin haritası
            t1 = self.an(i, 'yarın', -0.12) or d * 0.55
            out = []
            for k, it in enumerate(v.gorsel):
                a = t1 * k / len(v.gorsel)
                out += self._parcala(it, a, t1 / len(v.gorsel))
            return out + [HaritaKapanis(self.kod, sonraki, self.ac, t1, d - t1, self.tamam)]
        g = v.gorsel or []
        if not g:
            return [KonumCekim(Konum(self.ad, *self._merkez()), self.kod, self.ac, 0.0, d, self.tamam)]
        # başlangıç anları: kel verilmişse o kelime, yoksa eşit aralık (kelime başına yuvarlanır)
        bas = [0.0]
        for k, it in enumerate(g[1:], 1):
            bas.append(self.an(i, it.kel, -0.05) if getattr(it, 'kel', None) else None)
        bilinen = [(k, t) for k, t in enumerate(bas) if t is not None] + [(len(g), d)]
        for (k0, t0), (k1, t1) in zip(bilinen, bilinen[1:]):
            for k in range(k0 + 1, k1):
                hedef = t0 + (t1 - t0) * (k - k0) / (k1 - k0)
                kel_bas = [a for _, a, _ in self.kel[i]]
                bas[k] = min(kel_bas, key=lambda a: abs(a - hedef)) if kel_bas else hedef
        out = []
        for k, it in enumerate(g):
            t0 = bas[k]
            t1 = bas[k + 1] if k + 1 < len(g) else d
            out += self._parcala(it, t0, max(0.5, t1 - t0))
        return out

    def _merkez(self):
        il, _, _ = harita_veri()
        mx, my = il[self.kod]['m']
        kx = math.cos(math.radians(39.0)) * 111.32
        return (-(my / 10) / 110.57 + 39.0, (mx / 10) / kx + 35.0)

    def _parcala(self, it, t0, dur):
        """Uzun fotoğraf çekimini geniş -> yakın -> orta planlara böler (her 1,7-3 sn'de yeni görüntü)."""
        if isinstance(it, Konum):
            return [KonumCekim(it, self.kod, self.ac, t0, dur, self.tamam)]
        yol = self.yollar.get(it.dosya)
        if not yol:
            if os.environ.get('GITHUB_ACTIONS'):  # yayında asla yer tutucu görünmesin: il haritası
                return [KonumCekim(Konum(self.ad, *self._merkez()), self.kod, self.ac, t0, dur, self.tamam)]
            yol = yer_tutucu(it.dosya, self.ac)
        if it.bant or dur <= 3.3:
            return [FotoCekim(it, yol, t0, dur)]
        n = min(3, math.ceil(dur / 2.7))
        z0, z1 = it.zoom
        planlar = [((z0, z0 + 0.06), it.odak), ((z1 + 0.22, z1 + 0.30), it.odak), ((z0 + 0.12, z0 + 0.18), it.odak)]
        out, t = [], t0
        for k in range(n):
            pd = dur / n
            out.append(FotoCekim(it, yol, t, pd, zoom=planlar[k][0], odak=planlar[k][1]))
            t += pd
        return out

    # ---------------------------------------------------------- kare
    def kare(self, i, tl):
        v = self.v[i]
        tg = self.t_bas[i] + tl
        cek = self.cekim[i]
        c = cek[0]
        for x in cek:
            if tl >= x.t0 - 1e-6:
                c = x
        fr = c.ciz(tl - c.t0).convert('RGBA')
        if isinstance(c, FotoCekim):
            fr.alpha_composite(_skrim())
        else:
            fr.alpha_composite(_skrim_hafif())
        self._ust(fr, tg)
        if v.kanca:
            self._kanca(fr, v, tl)
        if v.harita:
            self._plaka(fr, i, tl)
        if v.kapanis:
            self._kapanis(fr, i, tl)
        if v.baslik:
            self._baslik(fr, i, tl)
        if v.sayi:
            self._sayi(fr, i, tl)
        if v.altyazi:
            self._altyazi(fr, i, tl)
        return fr.convert('RGB')

    def _ust(self, fr, tg):
        d = ImageDraw.Draw(fr, 'RGBA')
        y = 186
        d.rounded_rectangle((60, y, 1020, y + 7), radius=4, fill=(255, 255, 255, 55))
        d.rounded_rectangle((60, y, 60 + max(8, 960 * tg / self.toplam), y + 7), radius=4, fill=(255, 255, 255, 230))
        comp(fr, _marka(), 60, 210)

    def _kanca(self, fr, v, tl):
        im = _kanca_img(tuple(v.kanca), self.ac)
        s = 1.06 - 0.06 * eo3(tl / 0.35)
        if abs(s - 1) > 0.003:
            im = im.resize((int(im.width * s), int(im.height * s)), Image.BICUBIC)
        out = clamp((self.d[0] - tl) / 0.12)
        comp(fr, with_alpha(im, out), W / 2 - im.width / 2, v.kanca_y - im.height / 2)

    def _t_plaka(self, i):
        t = self.an(i, self.ad.split()[0], -0.12)
        return t if t > 0 else self.d[i] * 0.45

    def _plaka(self, fr, i, tl):
        u = tl - self._t_plaka(i)
        if u < 0:
            return
        im = plaka_img(self.kod, self.ad)
        k = 1.9 - 0.9 * eo3(u / 0.22)
        a = clamp(u / 0.12)
        if abs(k - 1) > 0.003:
            im = im.resize((int(im.width * k), int(im.height * k)), Image.BICUBIC)
        comp(fr, with_alpha(im, a), W / 2 - im.width / 2, 1330 - im.height / 2)
        if u > 0.25:
            hp = hap(f'{int(self.kod)}/81 · PLAKA PLAKA TÜRKİYE', boyut=34, fpath=POPB)
            comp(fr, with_alpha(hp, clamp((u - 0.25) / 0.25)), W / 2 - hp.width / 2, 1450)

    def _kapanis(self, fr, i, tl):
        if not self.sonraki:
            return
        kod, ad = self.sonraki
        t = self.an(i, 'yarın', -0.1)
        u = tl - t
        if u < 0:
            return
        hp = hap('YARIN', fg='#111111', bg=self.ac, boyut=40)
        a = clamp(u / 0.2)
        comp(fr, with_alpha(hp, a), W / 2 - hp.width / 2, 300)
        im = plaka_img(kod, ad, 560)
        k = 1.6 - 0.6 * eo3(u / 0.25)
        im2 = im.resize((int(im.width * k), int(im.height * k)), Image.BICUBIC) if abs(k - 1) > 0.003 else im
        comp(fr, with_alpha(im2, a), W / 2 - im2.width / 2, 470 - im2.height / 2 + 40)

    def _baslik(self, fr, i, tl):
        v = self.v[i]
        no = sum(1 for x in self.v[:i + 1] if x.baslik) if self.b.get('numarali', True) else None
        im = baslik_img(no, v.baslik, self.ac)
        p = eo3(clamp((tl - 0.05) / 0.3))
        out = clamp((self.d[i] - tl) / 0.15)
        comp(fr, with_alpha(im, p * out), W / 2 - im.width / 2, 318 + 30 * (1 - p))

    def _sayi(self, fr, i, tl):
        s = self.v[i].sayi
        t = self.an(i, s.kel, -0.1) if s.kel else 0.3
        u = tl - t
        if u < 0:
            return
        if s.yazi is not None:
            metin = s.yazi
        else:
            p = eo3(clamp(u / 0.9))
            val = s.deger * p
            if isinstance(s.deger, float) and s.deger != int(s.deger):
                metin = f'{val:.1f}'.replace('.', ',')
            else:
                metin = f'{int(round(val)):,}'.replace(',', s.ayrac)
            metin = f'{s.onek}{metin}{s.sonek}'
        im = _sayi_img(metin, s.etiket, self.ac)
        k = 0.7 + 0.3 * eback(clamp(u / 0.35), 1.5)
        out = min(clamp((self.d[i] - tl) / 0.15), clamp((2.8 - u) / 0.25))
        if out <= 0:
            return
        if abs(k - 1) > 0.003:
            im = im.resize((max(1, int(im.width * k)), max(1, int(im.height * k))), Image.BICUBIC)
        comp(fr, with_alpha(im, clamp(u / 0.15) * out), W / 2 - im.width / 2, 760 - im.height / 2)

    def _altyazi(self, fr, i, tl):
        gruplar = _gruplar(self.kel[i])
        for gi, g in enumerate(gruplar):
            bas = g[0][1] - 0.06
            bitis = gruplar[gi + 1][0][1] - 0.06 if gi + 1 < len(gruplar) else g[-1][2] + 0.35
            if bas <= tl < bitis:
                aktif = 0
                for j, (_, a, b) in enumerate(g):
                    if tl >= a - 0.04:
                        aktif = j
                im = _altyazi_img(tuple(k for k, _, _ in g), aktif, self.ac)
                p = clamp((tl - bas) / 0.12)
                k = 0.88 + 0.12 * eo3(p)
                if abs(k - 1) > 0.003:
                    im = im.resize((int(im.width * k), int(im.height * k)), Image.BICUBIC)
                comp(fr, im, W / 2 - im.width / 2, 1150 - im.height / 2)
                return


@functools.lru_cache(None)
def _skrim_hafif():
    y = np.linspace(0, 1, H)[:, None]
    a = np.clip((0.2 - y) / 0.2, 0, 1) * 0.5 + np.zeros((1, W))
    arr = np.zeros((H, W, 4), np.uint8)
    arr[..., 3] = (a * 255).astype(np.uint8)
    return Image.fromarray(arr, 'RGBA')


@functools.lru_cache(None)
def _marka():
    lg = logo(54)
    f = font(POPB, 30)
    tw = int(f.getlength(HANDLE))
    im = Image.new('RGBA', (54 + 14 + tw + 6, 58), (0, 0, 0, 0))
    im.alpha_composite(lg, (0, 2))
    ImageDraw.Draw(im).text((68, 10), HANDLE, font=f, fill=(255, 255, 255, 225))
    return add_shadow(im, blur=6, off=2, op=0.55)


@functools.lru_cache(None)
def _kanca_img(satirlar, ac):
    return text_img([buyuk(s) for s in satirlar], ANTON, 148, accent=ac, lh=1.16, box=True, maxw=960)


@functools.lru_cache(None)
def _sayi_img(metin, etiket, ac):
    n = text_img(metin, ANTON, 210, color=ac, shadow=False, maxw=900)
    e = text_img(etiket, POPB, 46, shadow=False, maxw=860) if etiket else None
    w = max(n.width, e.width if e else 0) + 90
    h = n.height + (e.height + 4 if e else 0) + 50
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    ImageDraw.Draw(im).rounded_rectangle((0, 0, w - 1, h - 1), radius=44, fill=(8, 10, 18, 185))
    im.alpha_composite(n, ((w - n.width) // 2, 18))
    if e:
        im.alpha_composite(e, ((w - e.width) // 2, 18 + n.height - 6))
    return add_shadow(im, blur=18, off=10, op=0.5)


def _gruplar(kelimeler, en_fazla=3, karakter=16):
    out, g = [], []
    for k in kelimeler:
        uzun = sum(len(x[0]) + 1 for x in g) + len(k[0])
        if g and (len(g) >= en_fazla or uzun > karakter):
            out.append(g)
            g = []
        g.append(k)
        if re.search(r'[.!?;:,…]$', k[0]):
            out.append(g)
            g = []
    if g:
        out.append(g)
    return out


@functools.lru_cache(None)
def _altyazi_img(kelimeler, aktif, ac):
    f = font(POPB, 74)
    temiz = [re.sub(r'[,.;:!?…]+$', '', k) for k in kelimeler]
    bosluk = f.getlength(' ')
    ws = [f.getlength(k) for k in temiz]
    w = int(sum(ws) + bosluk * (len(ws) - 1) + 40)
    asc, desc = f.getmetrics()
    h = asc + desc + 30
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    x = 20
    for j, (k, kw) in enumerate(zip(temiz, ws)):
        renk = hexc(ac) if j == aktif else (255, 255, 255, 255)
        d.text((x, 12), k, font=f, fill=renk, stroke_width=8, stroke_fill=(0, 0, 0, 255))
        x += kw + bosluk
    return add_shadow(im, blur=10, off=4, op=0.45)


# ================================================================== çizim (paralel)
VIDEO = None


def _vurus_ciz(args):
    i, klasor = args
    v = VIDEO
    n = int(round(v.d[i] * FPS))
    son = os.path.join(klasor, f'v{i:02d}.mp4')
    tmp = son + '.tmp.mp4'
    cmd = ['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}',
           '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '19',
           '-pix_fmt', 'yuv420p', '-r', str(FPS), tmp]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for k in range(n):
        p.stdin.write(v.kare(i, k / FPS).tobytes())
    p.stdin.close()
    if p.wait() != 0:
        raise RuntimeError(f'ffmpeg vuruş {i} kodlanamadı')
    os.replace(tmp, son)
    return son


def ciz(video, klasor, isci=None):
    global VIDEO
    VIDEO = video
    from multiprocessing import Pool
    # uzun vuruşlar önce başlasın
    sira = sorted(range(len(video.v)), key=lambda i: -video.d[i])
    with Pool(isci or os.cpu_count() or 2) as p:
        list(p.imap_unordered(_vurus_ciz, [(i, klasor) for i in sira]))
    return [os.path.join(klasor, f'v{i:02d}.mp4') for i in range(len(video.v))]


# ================================================================== ses: müzik yatağı + miks
DIZILER = [  # (bpm, akorlar [MIDI]) — minör, sakin, merak uyandıran
    (84, [[57, 60, 64], [53, 57, 60], [48, 52, 55], [55, 59, 62]]),   # Am F C G
    (80, [[50, 53, 57], [46, 50, 53], [53, 57, 60], [48, 52, 55]]),   # Dm Bb F C
    (86, [[52, 55, 59], [48, 52, 55], [55, 59, 62], [50, 54, 57]]),   # Em C G D
    (82, [[55, 58, 62], [51, 55, 58], [46, 50, 53], [53, 57, 60]]),   # Gm Eb Bb F
]


def _hz(n):
    return 440 * 2 ** ((n - 69) / 12)


def muzik(toplam, secim=0, seed=5):
    bpm, akor = DIZILER[secim % len(DIZILER)]
    n = int(toplam * SR) + SR
    t = np.arange(n) / SR
    out = np.zeros(n)
    vurus = 60 / bpm
    olcu = vurus * 4
    rng = np.random.default_rng(seed)
    for i in range(int(toplam / olcu) + 2):
        ch = akor[i % len(akor)]
        s = i * olcu
        i0, i1 = int(s * SR), min(n, int((s + olcu + 1.2) * SR))
        if i0 >= n:
            break
        u = t[i0:i1] - s
        env = np.minimum(1, u / 0.9) * np.clip((olcu + 1.2 - u) / 1.2, 0, 1)
        sig = np.zeros_like(u)
        for nota in ch + [ch[0] - 12]:
            f = _hz(nota)
            for h, amp in ((1, 1.0), (2, 0.32), (3, 0.14), (4, 0.06)):
                for det in (-0.0018, 0.0018):
                    sig += amp * np.sin(2 * np.pi * f * h * (1 + det) * u + rng.uniform(0, 6.28))
        out[i0:i1] += 0.022 * env * sig
        # alt bas
        out[i0:i1] += 0.10 * np.sin(2 * np.pi * _hz(ch[0] - 24) * u) * env
        # yumuşak "felt piano" arpej: her vuruşta bir nota
        for k in range(4):
            bs = s + k * vurus
            j0, j1 = int(bs * SR), min(n, int((bs + 1.6) * SR))
            if j0 >= n:
                break
            uu = t[j0:j1] - bs
            f = _hz(ch[(k * 2) % 3] + 12 + (12 if k == 3 else 0))
            pl = (np.sin(2 * np.pi * f * uu) + 0.25 * np.sin(4 * np.pi * f * uu)) * np.exp(-uu * 3.2) * np.minimum(1, uu / 0.006)
            out[j0:j1] += 0.05 * pl
        # çok hafif nabız (1. ve 3. vuruş)
        for k in (0, 2):
            bs = s + k * vurus
            j0, j1 = int(bs * SR), min(n, int((bs + 0.4) * SR))
            if j0 >= n:
                break
            uu = t[j0:j1] - bs
            ph = 2 * np.pi * (48 * uu + 40 / 14 * (1 - np.exp(-14 * uu)))
            out[j0:j1] += 0.10 * np.sin(ph) * np.exp(-uu * 8)
    # yumuşatma: kutu filtresiyle ≈ 3,5 kHz üstünü azalt (sert, "elektronik" tınıyı alır)
    k = int(SR / 3500)
    y = np.convolve(out, np.ones(k) / k, 'same')
    return y[:int(toplam * SR)]


def efekt(tur):
    if tur == 'damga':
        L = int(0.6 * SR)
        u = np.arange(L) / SR
        govde = np.sin(2 * np.pi * (52 * u + 30 / 18 * (1 - np.exp(-18 * u)))) * np.exp(-u * 7)
        rng = np.random.default_rng(3)
        nz = rng.normal(0, 1, L)
        nz = np.convolve(nz, np.ones(30) / 30, 'same') * np.exp(-u * 30)
        return 0.9 * govde + 0.5 * nz
    if tur == 'tik':
        L = int(0.25 * SR)
        u = np.arange(L) / SR
        return 0.35 * (np.sin(2 * np.pi * 1760 * u) + 0.5 * np.sin(2 * np.pi * 2640 * u)) * np.exp(-u * 16)
    return np.zeros(1)


def miks(video, yol):
    toplam = video.toplam
    n = int(toplam * SR)
    ses = np.zeros(n)
    for x, t0, bas in zip(video.sesler, video.t_bas, video.bas):
        i0 = int((t0 + bas) * SR)
        L = min(len(x), n - i0)
        if L > 0:
            ses[i0:i0 + L] += x[:L]
    hp = np.convolve(ses, np.ones(400) / 400, 'same')  # ~110 Hz altını kes (uğultu)
    ses = ses - hp
    tepe = np.max(np.abs(ses)) + 1e-9
    ses = ses / tepe * 0.8
    win = int(0.4 * SR)
    ses_rms = np.sqrt(np.convolve(ses ** 2, np.ones(win) / win, 'same'))
    konusur = ses_rms > ses_rms.max() * 0.12
    hedef_ses = np.median(ses_rms[konusur]) if konusur.any() else 0.2
    m = muzik(toplam, int(video.kod) % len(DIZILER))
    m_rms = np.sqrt(np.mean(m ** 2)) + 1e-9
    m = m / m_rms * hedef_ses * 10 ** (-15 / 20)  # konuşma yokken sesin 15 dB altı
    # yan zincir: konuşurken 6 dB daha kıs (yavaş bırakma, pompalama yok)
    g = konusur.astype(float)
    k = int(0.7 * SR)
    g = np.convolve(g, np.ones(k) / k, 'same')
    g = np.clip(g * 1.8, 0, 1)
    m = m * (1 - 0.5 * g)
    # efektler (yalnızca plaka damgası ve sayı kartı)
    for i, v in enumerate(video.v):
        if v.harita:
            _ekle(m, efekt('damga') * hedef_ses * 1.6, video.t_bas[i] + video._t_plaka(i))
        if v.sayi and v.sayi.kel:
            _ekle(m, efekt('tik') * hedef_ses * 0.9, video.t_bas[i] + video.an(i, v.sayi.kel, -0.1))
    out = ses + m
    fo = int(1.0 * SR)
    out[-fo:] *= np.linspace(1, 0, fo)
    out[:200] *= np.linspace(0, 1, 200)
    out = np.tanh(out * 1.05) / np.tanh(1.05)
    out = out / (np.max(np.abs(out)) + 1e-9) * 0.9
    st = np.stack([out, out], 1)
    with wave.open(yol, 'wb') as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes((st * 32767).astype(np.int16).tobytes())


def _ekle(dizi, sig, t):
    i0 = int(max(0, t) * SR)
    i1 = min(len(dizi), i0 + len(sig))
    if i1 > i0:
        dizi[i0:i1] += sig[:i1 - i0]


def birlestir(video, parcalar, klasor, mp4):
    lst = os.path.join(klasor, 'liste.txt')
    with open(lst, 'w') as f:
        f.writelines(f"file '{p}'\n" for p in parcalar)
    sessiz = os.path.join(klasor, 'sessiz.mp4')
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy', sessiz],
                   check=True)
    wav = os.path.join(klasor, 'ses.wav')
    miks(video, wav)
    tmp = mp4[:-4] + '.tmp.mp4'
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', sessiz, '-i', wav, '-map', '0:v', '-map', '1:a',
                    '-c:v', 'copy', '-af', 'loudnorm=I=-14:TP=-1.5:LRA=8', '-ar', '44100', '-c:a', 'aac', '-b:a', '192k',
                    '-shortest', '-movflags', '+faststart', tmp], check=True)
    os.replace(tmp, mp4)
