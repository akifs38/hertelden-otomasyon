# Anadolu Efsaneleri — Kız Kulesi (3 bölüm), 3. bölüm (son)
from kit import *

BOLUM = dict(
    kimlik='efs07_kizkulesi3',
    zaman='2026-12-13 12:30',
    baslik='Kız Kulesi 3. bölüm: Sepetteki sır',
    ses='Puck',
    hiz=1.12,
    satirlar=[
        'Sepetin içinde bir yılan saklanıyordu! Anadolu Efsaneleri: Kız Kulesi, üçüncü bölüm.',
        'Prenses sepeti sevinçle açar. Üzümlerin arasından küçük bir yılan çıkar.',
        'Yılan prensesi sokar. Haberi alan kral, bir kayıkla kuleye koşar.',
        'Ama çok geç kalmıştır. Anlatıya göre prenses, babasının kollarında sonsuz bir uykuya dalar.',
        'Kehanetten kaçılamamıştır. O günden beri bu kuleye Kız Kulesi denir.',
        'Kız Kulesi, iki yıllık restorasyonun ardından iki bin yirmi üçte anıt müze olarak açıldı. Yeni efsane yarın, takip et!',
    ],
    ek={3: 0.5, 4: 0.4},
    aciklama='''Sepetin içinde bir yılan saklanıyordu! 🐍🧺 Anadolu Efsaneleri: Kız Kulesi — son bölüm

Prenses, 18. doğum gününde babasının gönderdiği meyve sepetini sevinçle açar. Üzümlerin arasından küçük bir yılan çıkar ve prensesi sokar. Haberi alan kral bir kayıkla kuleye koşar ama çok geç kalmıştır: Anlatıya göre prenses, babasının kollarında sonsuz bir uykuya dalar. Kehanetten kaçılamamıştır. O günden beri bu kuleye Kız Kulesi denir.

🗼 Bu efsanenin başka anlatımları da var; birinde Battal Gazi, kuleye kapatılan sevgilisini kurtarır.
🏛️ Kız Kulesi, Kültür ve Turizm Bakanlığının 2 yıllık restorasyonunun ardından 11 Mayıs 2023’te anıt müze olarak yeniden ziyarete açıldı.

Yeni efsane yarın 12:30’da! Önceki bölümler profilde 👆
Takip et: @hertelden.60snbilgi''',
    etiketler=['#kızkulesi', '#anadoluefsaneleri', '#efsane', '#üsküdar', '#hertelden'],
    ilk_yorum='Sıradaki efsane Yedi Uyurlar! Kız Kulesi’ne gidip içini gören var mı?',
)


def kur(T):
    ac = '#FFC857'
    d = T.d
    s = [
        Scene(d[0], [sepet_dyn(540, 1130, 1.45, -0.3, t_goz=-0.3),
                     A(['SEPETTE', '*BİR YILAN!*'], 480, -0.2, 116, ac, sfx='whoosh'),
                     chip(f'{DIZI} • KIZ KULESİ 3', ac, 1445, T.kel(0, 'Anadolu'))]),
        Scene(d[1], [kule_oda_dyn(0.0, 1150, t_prenses=0.1, ac=ac),
                     sepet_dyn(760, 1305, 0.75, 0.2, t_goz=T.kel(1, 'Üzümlerin')),
                     B(['Prenses sepeti *açtı*'], 430, 0.0, 58, ac),
                     E('\U0001F40D', 1060, 120, T.kel(1, 'yılan'), x=760, sfx='pop')]),
        Scene(d[2], [kizkulesi_dyn(0.0, 1250, kule='tam', ac=ac),
                     kayik_dyn(-160, 300, 1395, T.kel(2, 'kral'), 2.0),
                     A('*YILAN SOKTU!*', 450, T.kel(2, 'sokar'), 104, ac, sfx='thump'),
                     M('Kral bir kayıkla kuleye koştu', 590, T.kel(2, 'kral'), 42)]),
        Scene(d[3], [kule_oda_dyn(0.0, 1150, t_prenses=None, ac=ac),
                     B(['Çok geç *kalmıştı…*'], 430, 0.0, 60, ac),
                     M('Anlatıya göre prenses sonsuz bir uykuya daldı', 570, T.kel(3, 'Anlatıya'), 40)]),
        Scene(d[4], [kizkulesi_dyn(0.0, 1250, kule='tam', isik=True, ac=ac),
                     M('Kehanetten kaçılamadı…', 420, 0.0, 44),
                     A('*KIZ KULESİ*', 560, T.kel(4, 'Kız'), 120, ac, sfx='ding')]),
        Scene(d[5], [kizkulesi_dyn(0.0, 1130, kule='tam', isik=True, ac=ac),
                     chip('ÜSKÜDAR • İSTANBUL', ac, 400, 0.0),
                     B('2023’ten beri *anıt müze*', 490, T.kel(5, 'iki bin'), 50, ac),
                     El(follow_btn(), 540, 1440, T.kel(5, 'takip'), 'pop', idle='pulse', sfx='pop')]),
    ]
    return Video(BOLUM['kimlik'], 'Kız Kulesi 3', ('#050B18', '#102A4C'), ('#1F5FA8', '#5BA8E0', '#C9A227'), ac, s,
                 {'bpm': 84, 'chords': [[50, 53, 57], [46, 50, 53], [48, 52, 55], [45, 49, 52]]})
