from kit import *

BOLUM = dict(
    kimlik='il06_ankara',
    zaman='2026-12-08 20:30',
    baslik='06 Ankara: Denizi olmayan şehrin adı “çapa”',
    ses='Puck',
    hiz=1.12,
    satirlar=[
        'Denizi olmayan başkentin adı neden çapa? Plaka sıfır altı: Ankara!',
        'Antik adı Ankyra, Yunancada çapa demek. O dönemin sikkelerinde çapa resmi bile var.',
        'Bin dokuz yüz yirmi üçte başkent olduğunda nüfusu sadece yirmi bin civarındaydı.',
        'Ankara keçisi, Ankara kedisi ve Ankara tavşanı; üçü de adını bu şehirden alıyor.',
        'Augustus Tapınağı’nda, Roma İmparatoru Augustus’un yazıtının en sağlam kopyası duruyor.',
        'Sıradaki il Antalya. Senin ilin kaçıncı sırada? Yorumlara yaz!',
    ],
    ek={1: 0.4, 3: 0.8},
    aciklama='''Denizi olmayan başkentin adı neden “çapa”? ⚓ Plaka 06: Ankara!

⚓ Antik adı Ankyra, Yunancada “çapa” demek; o dönemin sikkelerinde çapa resmi bile var.
🏛️ 1923’te başkent olduğunda nüfusu yalnızca 20 bin civarındaydı.
🐐🐈🐇 Ankara keçisi, Ankara kedisi ve Ankara tavşanı adını bu şehirden alıyor.
📜 Augustus Tapınağı’nda, Roma İmparatoru Augustus’un yazıtının en sağlam kopyası duruyor.

Sıradaki il: 07 Antalya. Senin ilin kaçıncı sırada? Yorumlara yaz 👇
Takip et: @hertelden.60snbilgi''',
    etiketler=['#ankara', '#başkent', '#plakaplakatürkiye', '#türkiye', '#hertelden'],
    ilk_yorum='Ankara kedisi mi, Ankara tavşanı mı? Favorin hangisi?',
)


def kur(T):
    ac = '#FFCA4F'
    d = T.d
    s = [
        Scene(d[0], [coin_dyn(540, 920, 230, -0.9),
                     A(['DENİZİ YOK,', '*ADI ÇAPA!*'], 490, -0.2, 120, ac, sfx='whoosh'),
                     El(plate('06', 'ANKARA', 500), 540, 1360, T.kel(0, 'Plaka'), 'pop', sfx='pop')]),
        Scene(d[1], [chip('ANTİK ÇAĞ', ac, 400, 0.0), A('*ANKYRA*', 620, 0.1, 140, ac),
                     M('Yunanca: “çapa”', 750, T.kel(1, 'Yunancada'), 46),
                     coin_dyn(540, 1050, 150, T.kel(1, 'sikkelerinde')),
                     B(['Sikkelerde bile *çapa* var!'], 1330, T.kel(1, 'sikkelerinde'), 50, ac, sfx='ding')]),
        Scene(d[2], [chip('13 EKİM 1923 • BAŞKENT', ac, 400, 0.0), E(FLAG, 640, 150, 0.1, idle='float'),
                     B('Başkent olduğunda nüfusu', 930, 0.2, 52),
                     counter(lambda v: f'~{int(round(v / 1000))} BİN', 20000, 1110, T.kel(2, 'sadece'), 1.0, 150, ac, sfx='ding')]),
        Scene(d[3], [A(['ADINI ANKARA’DAN', '*ALAN ÜÇLÜ*'], 470, 0.0, 100, ac),
                     animals_dyn((T.kel(3, 'keçisi'), T.kel(3, 'kedisi'), T.kel(3, 'tavşanı')), 860),
                     M('Dünyada “Angora” adıyla biliniyorlar', 1260, T.kel(3, 'üçü'), 38)]),
        Scene(d[4], [B('Augustus Tapınağı', 420, 0.0, 60, ac), temple_dyn(ac, T.kel(4, 'yazıtının'), 1060),
                     B(['Yazıtın *en sağlam* kopyası'], 1240, T.kel(4, 'en sağlam'), 50, ac),
                     M('“Yazıtların Kraliçesi” diye anılıyor', 1340, T.kel(4, 'duruyor'), 36)]),
        series_cta(d[5], 6, '07', 'ANTALYA', ac, T.kel(5, 'Senin'), T.kel(5, 'Yorumlara')),
    ]
    return Video(BOLUM['kimlik'], 'Ankara', ('#0B0D18', '#24203A'), ('#E30A17', '#FFCA4F', '#5B6CFF'), ac, s,
                 {'bpm': 98, 'chords': [[55, 59, 62], [52, 55, 59], [53, 57, 60], [50, 53, 57]]})
