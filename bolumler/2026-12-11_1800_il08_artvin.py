from kit import *

BOLUM = dict(
    kimlik='il08_artvin',
    zaman='2026-12-11 18:00',
    baslik='08 Artvin: Yedi kez taşınan ilçe',
    ses='Puck',
    hiz=1.12,
    satirlar=[
        'Bir ilçe tam yedi kez taşınır mı? Plaka sıfır sekiz: Artvin!',
        'Yusufeli, yüz elli yıllık tarihinde yedi kez taşındı. Eski merkezi artık baraj gölünün altında.',
        'Yusufeli Barajı tam iki yüz yetmiş beş metre. Türkiye’nin en yüksek barajı!',
        'Macahel’deki Camili, Türkiye’nin ilk UNESCO biyosfer rezervi. Doğası koruma altında.',
        'Hopa’nın hamsili ekmeği coğrafi işaretli. Ekmeğin içinde balık var!',
        'Sıradaki il Aydın. Senin ilin kaçıncı sırada? Yorumlara yaz!',
    ],
    ek={1: 0.4, 2: 0.4},
    aciklama='''Bir ilçe tam 7 kez taşınır mı? 🏠 Plaka 08: Artvin!

🏠 Yusufeli, yaklaşık 150 yıllık tarihinde 7 kez taşındı. Eski ilçe merkezi 2023’te baraj gölünün altında kaldı.
🏗️ Yusufeli Barajı 275 metreyle Türkiye’nin en yüksek barajı.
🌲 Macahel’deki Camili, 2005’te UNESCO tarafından ilan edilen Türkiye’nin ilk biyosfer rezervi.
🐟 Hopa’nın hamsili ekmeği coğrafi işaretli; ekmeğin içinde hamsi var!

Sıradaki il: 09 Aydın. Senin ilin kaçıncı sırada? Yorumlara yaz 👇
Takip et: @hertelden.60snbilgi''',
    etiketler=['#artvin', '#yusufeli', '#plakaplakatürkiye', '#türkiye', '#hertelden'],
    ilk_yorum='Macahel’i ya da yeni Yusufeli’ni gören var mı? Yorumlara yaz!',
)


def kur(T):
    ac = '#A6E35A'
    d = T.d
    s = [
        kanca_scene(d[0], valley_town_dyn(t_rise=-0.3, rise_dur=3.5, cy=1290, t0=-0.3, level0=0.15, level1=0.95),
                    ['YEDİ KEZ', '*TAŞINAN İLÇE!*'], ac, '08', 'ARTVİN', T.kel(0, 'Plaka')),
        Scene(d[1], [chip('YUSUFELİ • ~150 YIL', ac, 400, 0.0),
                     moves_dyn(ac, T.kel(1, 'yedi') - 0.6, 0.26, 700),
                     counter(lambda v: f'{max(1, int(round(v)))} KEZ', 7, 900, T.kel(1, 'yedi'), 1.0, 140, ac, sfx='ding'),
                     sunken_dyn(T.kel(1, 'Eski') + 0.2, 1.4, 1240, T.kel(1, 'Eski') - 0.1),
                     B('Eski merkez *suların altında*', 1350, T.kel(1, 'baraj'), 50, ac)]),
        Scene(d[2], [counter(lambda v: f'{int(round(v))} m', 275, 440, T.kel(2, 'iki yüz'), 1.2, 140, ac, sfx='ding'),
                     dam_dyn(ac, T.kel(2, 'iki yüz'), 1220, 0.0),
                     B(['Türkiye’nin', '*en yüksek* barajı'], 1370, T.kel(2, 'Türkiye'), 56, ac)]),
        Scene(d[3], [chip('UNESCO • 2005', ac, 400, 0.0),
                     B('Macahel • Camili', 500, 0.1, 58, ac),
                     forest_valley_dyn(1190, 0.0),
                     B(['Türkiye’nin *ilk*', 'biyosfer rezervi'], 1310, T.kel(3, 'ilk'), 56, ac, sfx='ding'),
                     M('Doğası koruma altında', 1440, T.kel(3, 'Doğası'), 38)]),
        Scene(d[4], [A(['HAMSİLİ', '*EKMEK*'], 500, 0.0, 116, ac),
                     hamsi_bread_dyn(540, 900, 270, 0.2),
                     chip('HOPA • COĞRAFİ İŞARET', ac, 1200, T.kel(4, 'coğrafi')),
                     B(['Ekmeğin içinde', '*balık var!*'], 1360, T.kel(4, 'Ekmeğin'), 58, ac, sfx='pop')]),
        series_cta(d[5], 8, '09', 'AYDIN', ac, T.kel(5, 'Senin'), T.kel(5, 'Yorumlara')),
    ]
    return Video(BOLUM['kimlik'], 'Artvin', ('#06140C', '#123222'), ('#3FA34D', '#2E86AB', '#A6E35A'), ac, s,
                 {'bpm': 96, 'chords': [[52, 55, 59], [55, 59, 62], [50, 53, 57], [48, 52, 55]]})
