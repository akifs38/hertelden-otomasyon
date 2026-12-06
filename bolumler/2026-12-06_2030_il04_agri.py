from kit import *

BOLUM = dict(
    kimlik='il04_agri',
    zaman='2026-12-06 20:30',
    baslik='04 Ağrı: Türkiye’nin çatısı',
    ses='Puck',
    hiz=1.12,
    satirlar=[
        'Plaka sıfır dört: Ağrı! Türkiye’nin çatısı burada.',
        'Ağrı Dağı tam beş bin yüz otuz yedi metre. Türkiye’nin en yüksek dağı ve sönmüş bir yanardağ.',
        'Zirvesi dört mevsim karla kaplı. Türkiye’nin en büyük buzulu da burada.',
        'Rivayete göre Nuh’un Gemisi, tufandan sonra bu dağa oturdu.',
        'Doğubayazıt’taki İshak Paşa Sarayı’nın yapımı tam doksan dokuz yıl sürdü.',
        'Ünlü Meteor Çukuru ise bir araştırmaya göre aslında meteor değil, bir obruk olabilir.',
        'Sıradaki il: sıfır beş, Amasya. Senin ilin kaçıncı sırada? Yorumlara yaz!',
    ],
    ek={2: 0.6, 4: 0.8, 5: 0.8},
    aciklama='''Plaka 04: Ağrı! Türkiye’nin çatısı burada 🏔️🇹🇷

📏 Ağrı Dağı 5.137 metreyle Türkiye’nin en yüksek dağı ve sönmüş bir yanardağ.
❄️ Zirvesi dört mevsim karla kaplı; Türkiye’nin en büyük buzulu burada.
🚢 Rivayete göre Nuh’un Gemisi tufandan sonra bu dağa oturdu.
🏰 Doğubayazıt’taki İshak Paşa Sarayı’nın yapımı 99 yıl sürdü (1685–1784).
🕳️ Ünlü Meteor Çukuru’nun, bir araştırmaya göre aslında bir obruk olabileceği öne sürülüyor.

Sıradaki il: 05 Amasya. Senin ilin kaçıncı sırada? Yorumlara yaz 👇
Takip et: @hertelden.60snbilgi''',
    etiketler=['#ağrı', '#ağrıdağı', '#plakaplakatürkiye', '#türkiye', '#hertelden'],
    ilk_yorum='İshak Paşa Sarayı’nı gezen var mı? Yorumlara yaz!',
)


def kur(T):
    ac = '#7FD3FF'
    d = T.d
    s = [
        hook_scene(d[0], '04', 'AĞRI', ['TÜRKİYE’NİN', '*ÇATISI*', 'BURADA!'], ac,
                   sub='Plaka 04 • Doğu Anadolu', t_sub=T.kel(0, 'Türkiye')),
        Scene(d[1], [mountain_dyn(t_snow=99),
                     counter(lambda v: f'{int(round(v)):,} m'.replace(',', '.'), 5137, 430, T.kel(1, 'beş bin'), 1.4, 130, ac, sfx='ding'),
                     B(['Türkiye’nin *en yüksek* dağı'], 1320, T.kel(1, 'Türkiye'), 50, ac),
                     M('Sönmüş bir yanardağ', 1410, T.kel(1, 'sönmüş'), 38)]),
        Scene(d[2], [mountain_dyn(t_snow=T.kel(2, 'Zirvesi'), t_glow=T.kel(2, 'buzulu')),
                     B(['Dört mevsim *karla kaplı*'], 420, T.kel(2, 'dört'), 54, ac),
                     B(['Türkiye’nin', '*en büyük buzulu*'], 1340, T.kel(2, 'Türkiye'), 54, ac, sfx='ding')]),
        Scene(d[3], [chip('RİVAYET', ac, 400, 0.0), mountain_dyn(t_ark=T.kel(3, 'Nuh')),
                     E('\U0001F54A', 470, 100, T.kel(3, 'tufandan'), x=840),
                     B(['*Nuh’un Gemisi*', 'bu dağa oturdu'], 1340, T.kel(3, 'Nuh'), 56, ac)]),
        Scene(d[4], [B('İshak Paşa Sarayı', 400, 0.0, 58, ac), M('Doğubayazıt', 480, 0.3, 38), palace_dyn(0.0, 960),
                     counter(lambda v: f'{int(round(v))} YIL', 99, 1170, T.kel(4, 'doksan'), 1.2, 140, ac, sfx='ding'),
                     years_bar_dyn(ac, T.kel(4, 'doksan'), 1320)]),
        Scene(d[5], [B('Ünlü *Meteor Çukuru*', 420, 0.0, 54, ac),
                     crater_dyn(ac, T.kel(5, 'meteor değil'), T.kel(5, 'obruk'), 930),
                     M('Bir araştırmaya göre', 1350, T.kel(5, 'bir araştırmaya'), 40)]),
        series_cta(d[6], 4, '05', 'AMASYA', ac, T.kel(6, 'Senin'), T.kel(6, 'Yorumlara')),
    ]
    return Video(BOLUM['kimlik'], 'Ağrı', ('#06101C', '#1B2E4A'), ('#4FA3FF', '#9B7BFF', '#7FD3FF'), ac, s,
                 {'bpm': 94, 'chords': [[50, 53, 57], [46, 50, 53], [48, 52, 55], [45, 48, 52]]})
