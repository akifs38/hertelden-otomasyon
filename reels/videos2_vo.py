from videos2 import *


def durs(b):
    f = [round(x * F) for x in b]
    return [(f[i + 1] - f[i]) / F for i in range(len(f) - 1)]


def cta2(ac, q, ch, action, t_act, t_follow, dur):
    return Scene(dur, [B(q, 600, 0.0, 62, accent=ac),
                       E(ch, 870, 150, 0.4, sfx='pop'),
                       A(action, 1040, t_act, 110, accent=ac),
                       El(follow_btn(), 540, 1230, t_follow, 'pop', idle='pulse', sfx='pop'),
                       M('Her gün yeni bir bilgi', 1355, t_follow + 0.3, 38)])


def v_sky_vo():
    ac, blue = '#FFC94D', '#8FD3FF'
    d = durs([0, 3.857, 9.42, 19.175, 28.485, 38.07, 46.467, 51.0])
    s = [
        Scene(d[0], [chip('FİZİK • ÇOCUKLAR İÇİN DE', ac, 400, -0.3), clouds_dyn(),
                     A(['GÖKYÜZÜ', 'NEDEN *MAVİ?*'], 1040, -0.2, 160, blue, sfx='pop'),
                     M('Cevap sandığından çok daha ilginç', 1300, 1.7, 40)]),
        Scene(d[1], [B('Güneş ışığı beyaz görünür ama…', 420, 0.0, 52), prism_dyn(2.0),
                     B(['içinde gökkuşağının', '*bütün renkleri* vardır'], 1110, 2.2, 58, ac)]),
        Scene(d[2], [B('Havadaki moleküller ışığı saçar', 420, 0.0, 52), scatter_dyn(1.4),
                     A(['MAVİ, KIRMIZIDAN', '*5 KATTAN FAZLA*', 'SAÇILIR'], 1150, 3.6, 92, ac, sfx='ding'),
                     M(['Bu yüzden mavi ışık gökyüzünün', 'her yerinden gözümüze gelir'], 1390, 5.6, 36)]),
        Scene(d[3], [B(['Peki neden *mor* değil?'], 420, 0.0, 62, '#C28BFF'), spectrum_dyn(650)]
              + reason('☀', ['Güneş daha az', 'mor ışık yayar'], 930, 4.5)
              + reason('\U0001F441', ['Gözümüz mora', 'daha az duyarlıdır'], 1150, 7.2)),
        Scene(d[4], [B('Gün batımında ışığın yolu', 400, 0.0, 52), sunset_dyn(1.7, 5.4),
                     A(['NEREDEYSE *40 KAT*', 'DAHA UZUN!'], 1210, 3.1, 96, ac, sfx='ding'),
                     B(['Mavi yolda saçılır,', 'bize *turuncu ve kırmızı* kalır'], 1390, 5.4, 44, '#FF9A3C')]),
        Scene(d[5], [mars_dyn(), A(["MARS'TA", '*TAM TERSİ!*'], 520, 0.25, 140, '#9BD7FF', sfx='pop'),
                     B(['Gündüz gökyüzü turuncu,', 'gün batımı *mavi!*'], 800, 2.1, 56, '#9BD7FF'),
                     M(['Temsilî çizim. Gerçeğini NASA’nın', 'Curiosity aracı 2015’te görüntüledi'], 1400, 5.1, 34)]),
        cta2(ac, ['Bunu bilmeyen bir', 'arkadaşına gönder!'], '\U0001F4E9', 'PAYLAŞ', 0.6, 2.3, d[6]),
    ]
    return Video('gokyuzu_vo', 'Gökyüzü', ('#061A3A', '#0E4C8C'), ('#2FA8FF', '#7FD1FF', '#1B6BFF'), ac, s,
                 {'bpm': 96, 'chords': [[52, 55, 59], [48, 52, 55], [55, 59, 62], [50, 54, 57]]})


def v_yalova_vo():
    ac = '#FF6B5B'
    d = durs([0, 5.01, 11.96, 16.38, 20.98, 29.75, 39.37, 45.75])
    s = [
        Scene(d[0], [chip('TÜRKİYE • İLLER', ac, 400, -0.3), E(FLAG, 590, 160, -0.25, idle='float'),
                     A(["TÜRKİYE'NİN", 'EN KÜÇÜK İLİ', 'HANGİSİ?'], 920, -0.2, 130, ac, sfx='pop'),
                     A('*YALOVA!*', 1260, 3.9, 140, '#FFD23F', sfx='ding')]),
        Scene(d[1], [El(plate_img(), 540, 520, 0.0, 'pop', sfx='pop'),
                     counter(lambda v: f'{int(round(v))} km²', 798, 790, 1.1, 1.3, 200, ac),
                     M('Türkiye’nin yüzölçümü en küçük ili', 960, 1.6, 40),
                     B(['*1995*’te İstanbul’dan', 'ayrılarak il oldu'], 1170, 3.4, 58, ac)]),
        Scene(d[2], [B('Konya’nın içine…', 392, 0.0, 50), area_dyn(ac, 0.4),
                     A(["*50'DEN FAZLA*", 'YALOVA SIĞAR!'], 1240, 2.2, 96, ac, sfx='ding'),
                     M('Alanlar ölçekli kare olarak gösterildi', 1410, 2.7, 30, alpha=180)]),
        Scene(d[3], [B('Ama küçük ilin büyük bir hikâyesi var:', 470, 0.0, 46),
                     E('\U0001F3E1', 720, 190, 0.5, idle='float', x=380, sfx='pop'),
                     E('\U0001F333', 700, 220, 0.7, idle='float', x=700),
                     A(['*YÜRÜYEN*', 'KÖŞK'], 1060, 3.35, 170, ac, sfx='ding')]),
        Scene(d[4], [chip('1930 • YALOVA', ac, 400, 0.0), kosk_dyn(),
                     M(['Köşkün yanındaki ulu çınarın', 'dalı binaya zarar veriyordu'], 1200, 0.8, 40),
                     B(['Atatürk’ün kararı:', '*Dal kesilmeyecek, köşk kaydırılacak!*'], 1360, 5.1, 46, ac)]),
        Scene(d[5], [B('Köşk raylarla kaydırıldı', 400, 0.0, 54), kosk_dyn(0.6, 4.0, rails=True, accent=ac),
                     B(['Hem köşk hem de', '*400 yıllık çınar* kurtuldu'], 1340, 5.6, 50, '#7CE08A')]),
        cta2(ac, ['Senin ilinin ilginç bir', 'hikâyesi var mı?'], '\U0001F447', 'YORUMA YAZ', 3.2, 4.1, d[6]),
    ]
    return Video('yalova_vo', 'Yalova', ('#03201F', '#0A4744'), ('#18C3A8', '#E30A17', '#2E8BFF'), ac, s,
                 {'bpm': 98, 'chords': [[55, 59, 62], [52, 55, 59], [48, 52, 55], [50, 54, 57]]})


def v_ai_vo():
    ac, red = '#B8FF3D', '#FF4D6D'
    d = durs([0, 5.01, 13.52, 22.44, 29.34, 39.04, 44.58, 50.4])
    k4 = 3.4
    s = [
        Scene(d[0], [chip('YAPAY ZEKÂ GÜNDEMİ', ac, 400, -0.3),
                     E('\U0001F916', 600, 170, -0.25, idle='float', x=420), E('\U0001F6D2', 600, 170, -0.15, idle='float', x=660),
                     A(['YAPAY ZEKÂYA', 'ALIŞVERİŞ', 'YAPTIRDILAR'], 950, -0.2, 130, ac, sfx='pop'),
                     B('Sonuç şaşırttı!', 1270, 3.6, 60, sfx='pop')]),
        Scene(d[1], [B(['Yapay zekâdan alışveriş', 'sitelerine gelen ziyaretler'], 420, 0.0, 50), bars_dyn(ac, 5.6),
                     M('ABD, Şükran Günü • Adobe verileri', 1330, 1.2, 34)]),
        Scene(d[2], [B('Ama alışverişi bitiren çok az:', 1290, 0.3, 46),
                     A(['SADECE *BİNDE 4*'], 450, 2.6, 120, ac, sfx='ding'), dots_dyn(ac, 0.2, 5.8),
                     M('Black Friday • Kaynak: Bain & Company', 1390, 3.2, 30, alpha=180)]),
        Scene(d[3], [B('Visa’nın testi', 420, 0.0, 58), ring_dyn(red, 42, t0=3.4),
                     B(['asistanlar denemelerin', '%42’sinde *başarısız* oldu'], 1100, 4.6, 52, red),
                     M(['22 alışveriş asistanı test edildi;', 'bazıları yanlış ürünü seçti'], 1290, 1.0, 36)]),
        Scene(d[4], [B('Türkiye’den haber:', 410, 0.0, 54), E(FLAG, 540, 110, 0.1),
                     counter(lambda v: f'{int(round(v / 1000)) * 1000:,}'.replace(',', '.'), 100000, 700, k4, 1.2, 170, ac),
                     B('yapay zekâ uygulama profesyoneli', 860, k4 + 0.4, 46),
                     A('+10.000', 1010, 6.5, 110, sfx='pop'),
                     B('ileri düzey uzman', 1130, 6.7, 46),
                     chip('2 YIL İÇİNDE', ac, 1240, 7.4),
                     M('Sanayi ve Teknoloji Bakanı Mehmet Fatih Kacır, 4 Aralık', 1350, 7.8, 30, alpha=180)]),
        Scene(d[5], [counter(lambda v: f'{v / 1e6:.0f} MİLYON' if v > 999999 else f'{v / 1e6:.1f} MİLYON'.replace('.', ','), 5e6, 560, 0.7, 1.2, 170, ac),
                     B(['vatandaşa yapay zekâ', '*okuryazarlığı* hedefi'], 770, 1.4, 54, ac),
                     people(ac, n=24, top=990, t0=2.0)]),
        cta2(ac, ['Sen alışverişini bir', 'yapay zekâya emanet', 'eder miydin?'], '\U0001F914', 'YORUMA YAZ', 3.85, 4.4, d[6]),
    ]
    return Video('yapayzeka_vo', 'Yapay zekâ', ('#09091C', '#1A1340'), ('#7A5CFF', '#22D3EE', '#FF3D9A'), ac, s,
                 {'bpm': 102, 'chords': [[57, 60, 64], [53, 57, 60], [55, 59, 62], [52, 55, 59]]})


VO2 = {'gokyuzu_vo': v_sky_vo, 'yalova_vo': v_yalova_vo, 'yapayzeka_vo': v_ai_vo}
