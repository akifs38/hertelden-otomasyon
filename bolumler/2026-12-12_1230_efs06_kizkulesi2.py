# Anadolu Efsaneleri — Kız Kulesi (3 bölüm), 2. bölüm
from kit import *

BOLUM = dict(
    kimlik='efs06_kizkulesi2',
    zaman='2026-12-12 12:30',
    baslik='Kız Kulesi 2. bölüm: Denizin ortasındaki kule',
    ses='Puck',
    hiz=1.12,
    satirlar=[
        'Prenses denizin ortasında bir kuleye kapatıldı! Anadolu Efsaneleri: Kız Kulesi, ikinci bölüm.',
        'Anlatıya göre kral, Üsküdar açıklarındaki bir kayalığa kule yaptırır.',
        'Prenses kuleye yerleşir. Hiçbir yılan denizi geçip ona ulaşamaz.',
        'Yiyecekleri belli vakitlerde kayıkla gönderilir. Yıllar böyle geçer.',
        'On sekizinci doğum günü gelir. Kral, kızına bir sepet meyve gönderir.',
        'Sepetin içinde ne vardı? Devamı yarın on iki otuzda. Kaçırmamak için takip et!',
    ],
    ek={3: 0.3, 4: 0.6},
    aciklama='''Prenses, denizin ortasında bir kuleye kapatıldı! 🗼🌊 Anadolu Efsaneleri: Kız Kulesi — 2. bölüm

Anlatıya göre kral, kızını kehanetten korumak için Üsküdar açıklarındaki küçük bir kayalığa bir kule yaptırır. Prenses kuleye yerleşir; hiçbir yılan denizi geçip ona ulaşamaz. Yiyecekleri belli vakitlerde kayıkla gönderilir ve yıllar böyle geçer… Sonunda 18. doğum günü gelir. Kral, kızına doğum günü hediyesi olarak bir sepet meyve gönderir.

Sepetin içinde ne vardı? Son bölüm yarın 12:30’da 👀
Önceki bölümler profilde 👆
Takip et: @hertelden.60snbilgi''',
    etiketler=['#kızkulesi', '#anadoluefsaneleri', '#efsane', '#istanbul', '#hertelden'],
    ilk_yorum='Sence sepetin içinde ne vardı? Tahminini yorumlara yaz!',
)


def kur(T):
    ac = '#FFC857'
    d = T.d
    s = [
        Scene(d[0], [kizkulesi_dyn(-0.3, 1230, kule='tam', isik=True, ac=ac),
                     A(['KULEYE KAPATILAN', '*PRENSES!*'], 480, -0.2, 112, ac, sfx='whoosh'),
                     chip(f'{DIZI} • KIZ KULESİ 2', ac, 1445, T.kel(0, 'Anadolu'))]),
        Scene(d[1], [chip('ÜSKÜDAR AÇIKLARI', ac, 400, T.kel(1, 'Üsküdar')),
                     kizkulesi_dyn(0.0, 1250, kule=T.kel(1, 'kule') - 0.3, ac=ac),
                     B(['Küçük bir kayalığa', '*bir kule!*'], 540, T.kel(1, 'kayalığa'), 60, ac, sfx='ding')]),
        Scene(d[2], [kule_oda_dyn(0.0, 1150, t_prenses=0.1, ac=ac),
                     B(['Prenses *kuleye* yerleşti'], 430, 0.0, 58, ac),
                     E('\U0001F40D', 590, 130, T.kel(2, 'yılan'), x=420, sfx='pop'),
                     E('\U0001F6AB', 590, 170, T.kel(2, 'ulaşamaz'), x=420, sfx='pop'),
                     M('Hiçbir yılan ulaşamaz', 590, T.kel(2, 'Hiçbir'), 40, x=740, maxw=420)]),
        Scene(d[3], [kizkulesi_dyn(0.0, 1250, kule='tam', ac=ac),
                     kayik_dyn(-160, 260, 1395, 0.1, 2.2),
                     B(['Yiyecekler *kayıkla* geldi'], 440, T.kel(3, 'kayıkla'), 56, ac),
                     counter(lambda v: f'{5 + int(v)} YAŞ', 12, 590, T.kel(3, 'Yıllar'), 1.6, 96, ac, sfx='ding')]),
        Scene(d[4], [A('*18.* DOĞUM GÜNÜ', 520, 0.0, 110, ac, sfx='whoosh'),
                     kisi_dyn(300, 1290, 1.5, (120, 36, 60), T.kel(4, 'Kral'), tip='kral'),
                     sepet_dyn(730, 1100, 1.25, T.kel(4, 'sepet'), t_goz=T.son(4) + 0.2),
                     B(['Hediye: bir sepet *meyve*'], 1400, T.kel(4, 'sepet'), 50, ac, sfx='pop')]),
        hikaye_cta(d[5], ac, ['SEPETİN İÇİNDE', '*NE VARDI?*'], 0.0, T.kel(5, 'takip')),
    ]
    return Video(BOLUM['kimlik'], 'Kız Kulesi 2', ('#050B18', '#102A4C'), ('#1F5FA8', '#5BA8E0', '#C9A227'), ac, s,
                 {'bpm': 84, 'chords': [[50, 53, 57], [46, 50, 53], [48, 52, 55], [45, 49, 52]]})
