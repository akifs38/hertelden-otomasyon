from kit import *

BOLUM = dict(
    kimlik='il04_agri',
    zaman='2026-12-07 18:00',
    baslik='04 Ağrı: Türkiye’nin çatısı',
    ses='Puck',
    hiz=1.12,
    satirlar=[
        'Nuh’un Gemisi bu dağda mı? Plaka sıfır dört: Ağrı!',
        'Ağrı Dağı tam beş bin yüz otuz yedi metre. Türkiye’nin en yüksek dağı.',
        'Zirvesinde dört mevsim erimeyen, Türkiye’nin en büyük buzulu var.',
        'Rivayete göre Nuh’un Gemisi, tufandan sonra bu dağa oturdu.',
        'Doğubayazıt’taki İshak Paşa Sarayı’nın yapımı tam doksan dokuz yıl sürdü.',
        'Sıradaki il Amasya. Senin ilin kaçıncı sırada? Yorumlara yaz!',
    ],
    ek={4: 0.8},
    aciklama='''Nuh’un Gemisi bu dağda mı? 🚢🏔️ Plaka 04: Ağrı!

📏 Ağrı Dağı 5.137 metreyle Türkiye’nin en yüksek dağı.
❄️ Zirvesinde dört mevsim erimeyen, Türkiye’nin en büyük buzulu var.
🚢 Rivayete göre Nuh’un Gemisi tufandan sonra bu dağa oturdu.
🏰 Doğubayazıt’taki İshak Paşa Sarayı’nın yapımı 99 yıl sürdü (1685–1784).

Sıradaki il: 05 Amasya. Senin ilin kaçıncı sırada? Yorumlara yaz 👇
Takip et: @hertelden.60snbilgi''',
    etiketler=['#ağrı', '#ağrıdağı', '#plakaplakatürkiye', '#türkiye', '#hertelden'],
    ilk_yorum='İshak Paşa Sarayı’nı gezen var mı? Yorumlara yaz!',
)


def kur(T):
    ac = '#7FD3FF'
    d = T.d
    s = [
        Scene(d[0], [mountain_dyn(t_ark=0.5, peak=780, cy=1360, t0=-0.3),
                     A(['NUH’UN GEMİSİ', '*BU DAĞDA MI?*'], 490, -0.2, 118, ac, sfx='whoosh'),
                     El(plate('04', 'AĞRI', 470), 540, 1420, T.kel(0, 'Plaka'), 'pop', sfx='pop')]),
        Scene(d[1], [mountain_dyn(),
                     counter(lambda v: f'{int(round(v)):,} m'.replace(',', '.'), 5137, 430, 0.1, 1.2, 130, ac, sfx='ding'),
                     B(['Türkiye’nin *en yüksek* dağı'], 1320, T.kel(1, 'Türkiye'), 52, ac)]),
        Scene(d[2], [mountain_dyn(t_glow=0.2),
                     B(['Dört mevsim *erimeyen*'], 420, T.kel(2, 'dört'), 54, ac),
                     B(['Türkiye’nin', '*en büyük buzulu*'], 1340, T.kel(2, 'Türkiye'), 54, ac, sfx='ding')]),
        Scene(d[3], [chip('RİVAYET', ac, 400, 0.0), mountain_dyn(t_ark=T.kel(3, 'Nuh')),
                     E('\U0001F54A', 470, 100, T.kel(3, 'tufandan'), x=840),
                     B(['*Nuh’un Gemisi*', 'bu dağa oturdu'], 1340, T.kel(3, 'Nuh'), 56, ac)]),
        Scene(d[4], [B('İshak Paşa Sarayı', 400, 0.0, 58, ac), M('Doğubayazıt', 480, 0.3, 38), palace_dyn(0.0, 960),
                     counter(lambda v: f'{int(round(v))} YIL', 99, 1170, T.kel(4, 'doksan'), 1.2, 140, ac, sfx='ding'),
                     years_bar_dyn(ac, T.kel(4, 'doksan'), 1320)]),
        series_cta(d[5], 4, '05', 'AMASYA', ac, T.kel(5, 'Senin'), T.kel(5, 'Yorumlara')),
    ]
    return Video(BOLUM['kimlik'], 'Ağrı', ('#06101C', '#1B2E4A'), ('#4FA3FF', '#9B7BFF', '#7FD3FF'), ac, s,
                 {'bpm': 94, 'chords': [[50, 53, 57], [46, 50, 53], [48, 52, 55], [45, 48, 52]]})
