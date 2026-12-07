from kit import *

BOLUM = dict(
    kimlik='il07_antalya',
    zaman='2026-12-09 18:00',
    baslik='07 Antalya: Noel Baba’ya ilham veren azizin şehri',
    ses='Puck',
    hiz=1.12,
    satirlar=[
        'Noel Baba aslında Antalyalı mı? Plaka sıfır yedi: Antalya!',
        'Noel Baba’ya ilham veren Aziz Nikolaos, Patara’da doğdu, Demre’de piskopos oldu.',
        'Şehrin adı Bergama Kralı Attalos’tan geliyor. Antik adı Attaleia.',
        'Yanartaş’ta binlerce yıldır yerden alevler çıkıyor. Efsaneye göre ateş saçan Kimera burada yaşardı.',
        'Düden Şelalesi kırk metre yükseklikten doğrudan denize dökülüyor!',
        'Sıradaki il Artvin. Senin ilin kaçıncı sırada? Yorumlara yaz!',
    ],
    ek={2: 1.0, 3: 0.3},
    aciklama='''Noel Baba aslında Antalyalı mı? 🎁 Plaka 07: Antalya!

⛪ Noel Baba’ya ilham veren Aziz Nikolaos, Patara’da doğdu; 4. yüzyılda Myra’da (bugünkü Demre) piskoposluk yaptı.
👑 Şehrin adı Bergama Kralı II. Attalos’tan geliyor; antik adı Attaleia.
🔥 Olimpos yakınındaki Yanartaş’ta, yerden sızan metan gazı binlerce yıldır yanıyor. Efsaneye göre ateş saçan Kimera burada yaşardı.
🌊 Düden Şelalesi 40 metre yükseklikten doğrudan Akdeniz’e dökülüyor.

Sıradaki il: 08 Artvin. Senin ilin kaçıncı sırada? Yorumlara yaz 👇
Takip et: @hertelden.60snbilgi''',
    etiketler=['#antalya', '#noelbaba', '#plakaplakatürkiye', '#türkiye', '#hertelden'],
    ilk_yorum='Antalya’da en sevdiğin yer hangisi: Kaleiçi mi, Olimpos mu, Düden mi?',
)


def kur(T):
    ac = '#4FE3CF'
    d = T.d
    s = [
        kanca_scene(d[0], santa_hat_dyn(560, 1180, 1.0, t0=-0.3), ['NOEL BABA', '*ANTALYALI MI?*'],
                    ac, '07', 'ANTALYA', T.kel(0, 'Plaka')),
        Scene(d[1], [chip('AZİZ NİKOLAOS • 4. YÜZYIL', ac, 400, 0.0),
                     B('Noel Baba’ya *ilham veren* aziz', 515, 0.1, 50, ac),
                     church_dyn(ac, 1165, 0.2),
                     B('Doğduğu yer: *Patara*', 1265, T.kel(1, 'Patara'), 52, ac, sfx='pop'),
                     B('Piskoposluk: *Demre*', 1355, T.kel(1, 'Demre'), 52, ac, sfx='ding'),
                     M('İkisi de bugün Antalya’da', 1445, T.kel(1, 'piskopos'), 36)]),
        Scene(d[2], [B(['Adı bir', '*kraldan* geliyor'], 470, 0.0, 60, ac),
                     E('\U0001F451', 680, 150, 0.2, sfx='pop'),
                     M('Bergama Kralı II. Attalos', 820, T.kel(2, 'Bergama'), 44),
                     name_chain_dyn(ac, (T.kel(2, 'Antik'), T.kel(2, 'Antik') + 0.6, T.kel(2, 'Antik') + 1.2), 1000, 180)]),
        Scene(d[3], [chip('OLİMPOS • YANARTAŞ', ac, 400, 0.0),
                     B(['Binlerce yıldır', '*sönmeyen ateş*'], 530, 0.1, 58, ac, sfx='whoosh'),
                     flames_dyn(1200, 0.0),
                     M('Sebebi: yerden sızan metan gazı', 1270, T.kel(3, 'alevler'), 38),
                     B(['Efsanedeki *Kimera*', 'burada yaşardı'], 1395, T.kel(3, 'Efsaneye'), 50, ac, sfx='ding')]),
        Scene(d[4], [B('Düden Şelalesi', 400, 0.0, 60, ac),
                     waterfall_dyn(ac, T.kel(4, 'kırk'), 560, 1080, 0.0),
                     counter(lambda v: f'{int(round(v))} METRE', 40, 1310, T.kel(4, 'kırk'), 1.0, 110, ac, sfx='ding'),
                     B(['Doğrudan *denize* dökülüyor!'], 1440, T.kel(4, 'doğrudan'), 50, ac)]),
        series_cta(d[5], 7, '08', 'ARTVİN', ac, T.kel(5, 'Senin'), T.kel(5, 'Yorumlara')),
    ]
    return Video(BOLUM['kimlik'], 'Antalya', ('#04161C', '#0C3640'), ('#1FB5C9', '#FF7A59', '#FFC94D'), ac, s,
                 {'bpm': 100, 'chords': [[57, 60, 64], [53, 57, 60], [55, 59, 62], [52, 55, 59]]})
