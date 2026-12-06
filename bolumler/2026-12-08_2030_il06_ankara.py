from kit import *

BOLUM = dict(
    kimlik='il06_ankara',
    zaman='2026-12-08 20:30',
    baslik='06 Ankara: Denizi olmayan şehrin adı “çapa”',
    ses='Puck',
    hiz=1.12,
    satirlar=[
        'Plaka sıfır altı: Ankara! Başkent olduğunda nüfusu sadece yirmi bin civarındaydı.',
        'On üç Ekim bin dokuz yüz yirmi üçte Meclis kararıyla Türkiye’nin başkenti oldu.',
        'Antik adı Ankyra, Yunancada çapa demek. O dönemin sikkelerinde çapa resmi bile var.',
        'Augustus Tapınağı’nın duvarlarında, Roma İmparatoru Augustus’un yaptıklarını anlatan yazıtın en sağlam kopyası duruyor.',
        'Ankara keçisi, Ankara kedisi ve Ankara tavşanı; üçü de adını bu şehirden alıyor.',
        'Anıtkabir ise on Kasım bin dokuz yüz elli üçte açıldı ve her yıl milyonlarca kişi ziyaret ediyor.',
        'Sıradaki il: sıfır yedi, Antalya. Senin ilin kaçıncı sırada? Yorumlara yaz!',
    ],
    ek={2: 0.6, 4: 0.8},
    aciklama='''Plaka 06: Ankara! Başkent olduğunda nüfusu yaklaşık 20 bindi 🇹🇷

🏛️ 13 Ekim 1923’te Meclis kararıyla Türkiye’nin başkenti oldu.
⚓ Antik adı Ankyra, Yunancada “çapa” demek; o dönemin sikkelerinde çapa resmi bile var.
📜 Augustus Tapınağı’nda, Roma İmparatoru Augustus’un yaptıklarını anlatan yazıtın en sağlam kopyası duruyor.
🐐🐈🐇 Ankara keçisi, Ankara kedisi ve Ankara tavşanı adını bu şehirden alıyor.
🕊️ Anıtkabir 10 Kasım 1953’te açıldı; her yıl milyonlarca kişi ziyaret ediyor.

Sıradaki il: 07 Antalya. Senin ilin kaçıncı sırada? Yorumlara yaz 👇
Takip et: @hertelden.60snbilgi''',
    etiketler=['#ankara', '#başkent', '#plakaplakatürkiye', '#türkiye', '#hertelden'],
    ilk_yorum='Ankara kedisi mi, Ankara tavşanı mı? Favorin hangisi?',
)


def kur(T):
    ac = '#FFCA4F'
    d = T.d
    s = [
        hook_scene(d[0], '06', 'ANKARA', ['BAŞKENT OLDUĞUNDA', 'NÜFUSU SADECE', '*~20 BİN!*'], ac,
                   sub='Plaka 06 • Başkent', t_sub=T.kel(0, 'Başkent')),
        Scene(d[1], [chip('13 EKİM 1923', ac, 400, 0.0),
                     A(['TÜRKİYE’NİN', '*BAŞKENTİ*'], 760, T.kel(1, 'Türkiye'), 130, ac, sfx='ding'),
                     E(FLAG, 1100, 150, T.kel(1, 'Meclis'), idle='float'),
                     M('Meclis kararıyla', 1300, T.kel(1, 'Meclis'), 40)]),
        Scene(d[2], [B(['Antik adı: *Ankyra*'], 420, 0.0, 58, ac), M('Yunanca: “çapa”', 510, T.kel(2, 'Yunancada'), 42),
                     coin_dyn(540, 840, 210, T.kel(2, 'çapa')),
                     B(['Sikkelerde bile *çapa* var!'], 1200, T.kel(2, 'sikkelerinde'), 52, ac, sfx='ding'),
                     M('Denizi olmayan bir şehir için ilginç!', 1300, T.kel(2, 'resmi'), 36)]),
        Scene(d[3], [B('Augustus Tapınağı', 420, 0.0, 60, ac), temple_dyn(ac, T.kel(3, 'yazıtın'), 1060),
                     B(['Yazıtın *en sağlam* kopyası'], 1240, T.kel(3, 'en sağlam'), 50, ac),
                     M('“Yazıtların Kraliçesi” diye anılıyor', 1340, T.kel(3, 'duruyor'), 36)]),
        Scene(d[4], [A(['ADINI ANKARA’DAN', '*ALAN ÜÇLÜ*'], 470, 0.0, 100, ac),
                     animals_dyn((T.kel(4, 'keçisi'), T.kel(4, 'kedisi'), T.kel(4, 'tavşanı')), 860),
                     M('Dünyada “Angora” adıyla biliniyorlar', 1260, T.kel(4, 'üçü'), 38)]),
        Scene(d[5], [chip('ANITKABİR • 10 KASIM 1953', ac, 400, 0.0), anitkabir_dyn(1120),
                     B(['Her yıl *milyonlarca*', 'kişi ziyaret ediyor'], 1380, T.kel(5, 'her yıl'), 50, ac)]),
        series_cta(d[6], 6, '07', 'ANTALYA', ac, T.kel(6, 'Senin'), T.kel(6, 'Yorumlara')),
    ]
    return Video(BOLUM['kimlik'], 'Ankara', ('#0B0D18', '#24203A'), ('#E30A17', '#FFCA4F', '#5B6CFF'), ac, s,
                 {'bpm': 98, 'chords': [[55, 59, 62], [52, 55, 59], [53, 57, 60], [50, 53, 57]]})
