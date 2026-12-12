# Anadolu Efsaneleri — Yedi Uyurlar (3 bölüm), 1. bölüm
from kit import *

BOLUM = dict(
    kimlik='efs08_yediuyurlar1',
    zaman='2026-12-14 12:30',
    baslik='Yedi Uyurlar 1. bölüm: Mağaraya kaçış',
    ses='Puck',
    hiz=1.12,
    satirlar=[
        'Yedi genç, zalim bir kraldan kaçıp bir mağaraya sığındı! Anadolu Efsaneleri: Yedi Uyurlar, birinci bölüm.',
        'Anlatıya göre çok eski zamanlarda, Dakyanus adında zalim bir kral vardı.',
        'Kral, herkesin putlara tapmasını emreder. Yedi genç buna karşı çıkar.',
        'Gençler bir gece gizlice şehirden kaçar. Yolda bir köpek peşlerine takılır: Kıtmir.',
        'Bir dağda bir mağara bulurlar. Yorgun düşen gençler, orada derin bir uykuya dalar.',
        'Peki bu uyku ne kadar sürecekti? Devamı yarın on iki otuzda. Kaçırmamak için takip et!',
    ],
    ek={3: 0.4, 4: 0.6},
    aciklama='''Yedi genç, zalim bir kraldan kaçıp bir mağaraya sığındı! 🕯️⛰️ Anadolu Efsaneleri: Yedi Uyurlar — 1. bölüm

Anlatıya göre çok eski zamanlarda Dakyanus adında zalim bir kral vardır. Kral herkesin putlara tapmasını emreder; yedi genç buna karşı çıkar. Bir gece gizlice şehirden kaçarlar, yolda bir köpek de peşlerine takılır: Kıtmir. Bir dağda bir mağara bulurlar ve yorgun düşen gençler orada derin bir uykuya dalar…

📖 Bu hikâye Kur’an-ı Kerim’de Kehf Suresi’nde “Ashâb-ı Kehf” (Mağara Arkadaşları) olarak geçer; Hristiyan geleneğinde de “Efes’in Yedi Uyurları” diye anlatılır. Gençlerin sayısı ve adları anlatımlara göre değişir.

Bu uyku ne kadar sürecek? 2. bölüm yarın 12:30’da 👀
Önceki bölümler profilde 👆
Takip et: @hertelden.60snbilgi''',
    etiketler=['#yediuyurlar', '#anadoluefsaneleri', '#efsane', '#tarsus', '#hertelden'],
    ilk_yorum='Sence bu uyku ne kadar sürdü? Tahminini yorumlara yaz!',
)


def kur(T):
    ac = '#B9A7FF'
    d = T.d
    s = [
        Scene(d[0], [magara_dyn(-0.3, 1110, t_gencler=-0.3, t_uyku=-0.3, t_kopek=-0.3, ac=ac),
                     A(['KRALDAN KAÇAN', '*YEDİ GENÇ!*'], 480, -0.2, 112, ac, sfx='whoosh'),
                     chip(f'{DIZI} • YEDİ UYURLAR 1', ac, 1445, T.kel(0, 'Anadolu'))]),
        Scene(d[1], [chip('ÇOK ESKİ ZAMANLARDA', ac, 400, 0.0),
                     bizans_saray_dyn(0.0, 1300, t_kral=T.kel(1, 'Dakyanus')),
                     B(['Zalim kral', '*Dakyanus*'], 590, T.kel(1, 'Dakyanus'), 64, ac)]),
        Scene(d[2], [put_dyn(0.0, 1320, t_kral=0.1, t_gencler=T.kel(2, 'Yedi'), t_hayir=T.kel(2, 'karşı'), ac=ac),
                     B(['Herkes *putlara*', 'tapacak!'], 470, T.kel(2, 'herkesin'), 60, ac),
                     M('Yedi genç karşı çıktı', 645, T.kel(2, 'Yedi'), 42)]),
        Scene(d[3], [kacis_dyn(0.0, 1250, t_yuru=0.0, yuru_sure=d[3] * 0.85, t_kopek=T.kel(3, 'köpek')),
                     B(['Gece *gizlice* kaçtılar'], 430, 0.0, 56, ac),
                     A('*KITMİR*', 565, T.kel(3, 'Kıtmir'), 104, ac, sfx='ding')]),
        Scene(d[4], [magara_dyn(0.0, 1150, t_gencler=T.kel(4, 'Yorgun'), t_uyku=T.kel(4, 'uykuya'),
                                t_kopek=T.kel(4, 'Yorgun') + 0.4, ac=ac),
                     B(['Dağda bir *mağara*'], 430, T.kel(4, 'mağara'), 58, ac),
                     M('Derin bir uykuya daldılar…', 560, T.kel(4, 'derin'), 42)]),
        hikaye_cta(d[5], ac, ['BU UYKU NE KADAR', '*SÜRECEKTİ?*'], 0.0, T.kel(5, 'takip')),
    ]
    return Video(BOLUM['kimlik'], 'Yedi Uyurlar 1', ('#0A0716', '#24183A'), ('#4B3A8C', '#7A62C9', '#C9A24A'), ac, s,
                 {'bpm': 80, 'chords': [[45, 48, 52], [41, 45, 48], [43, 47, 50], [40, 43, 47]]})
