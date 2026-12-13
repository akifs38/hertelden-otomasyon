# Anadolu Efsaneleri — Yedi Uyurlar (3 bölüm), 3. bölüm (son)
from kit import *

BOLUM = dict(
    kimlik='efs10_yediuyurlar3',
    zaman='2026-12-16 12:30',
    baslik='Yedi Uyurlar 3. bölüm: Üç yüz dokuz yıl',
    ses='Puck',
    hiz=1.12,
    satirlar=[
        'Gençler tam üç yüz dokuz yıl uyumuştu! Anadolu Efsaneleri: Yedi Uyurlar, üçüncü bölüm.',
        'Anlatıya göre çarşıdakiler, Yemliha’nın bir hazine bulduğunu sanar. Onu hükümdarın huzuruna götürürler.',
        'Zalim Dakyanus çoktan ölmüştür. Yeni hükümdar adil biridir ve Yemliha’yı dikkatle dinler.',
        'Hükümdar ve halk mağaraya gider. Kur’an’a göre gençler, mağarada üç yüz dokuz yıl kalmıştır.',
        'Gençler halka her şeyi anlatır. Sonra mağarada son kez, huzurla uykuya dalarlar. Oraya bir mabet yapılır.',
        'Bugün Efes, Tarsus ve Afşin’de, Yedi Uyurlar’ın mağarası diye bilinen yerler var. Yeni efsane yarın, takip et!',
    ],
    ek={3: 0.5, 4: 0.6},
    aciklama='''Gençler tam 309 yıl uyumuştu! 😴⏳ Anadolu Efsaneleri: Yedi Uyurlar — son bölüm

Anlatıya göre çarşıdakiler, eski parayı gören Yemliha’nın bir hazine bulduğunu sanar ve onu hükümdarın huzuruna götürür. Zalim Dakyanus çoktan ölmüştür; yeni hükümdar adil biridir ve Yemliha’yı dikkatle dinler. Hükümdar ve halk mağaraya gider. Gençler halka her şeyi anlatır, sonra mağarada son kez, huzurla uykuya dalarlar. Oraya bir mabet yapılır.

📖 Kur’an-ı Kerim’e göre (Kehf Suresi, 25. ayet) gençler mağarada 300 yıl kaldı, buna 9 yıl daha eklendi: 309 yıl. Hristiyan anlatımlarında süre farklıdır; uykunun yaklaşık 200 yıl sürdüğünü söyleyenler de var.
📍 Anadolu’da Efes, Tarsus ve Afşin (Kahramanmaraş), Yedi Uyurlar’ın mağarası olarak gösterilen yerler arasında.

Yeni efsane yarın 12:30’da! Önceki bölümler profilde 👆
Takip et: @hertelden.60snbilgi''',
    etiketler=['#yediuyurlar', '#anadoluefsaneleri', '#efsane', '#afşin', '#hertelden'],
    ilk_yorum='Sıradaki efsane: Erciyes ile Ali Dağı! Yedi Uyurlar mağaralarından birini gören var mı?',
)


def kur(T):
    ac = '#B9A7FF'
    d = T.d
    s = [
        Scene(d[0], [magara_dyn(-0.3, 1110, t_gencler=-0.3, t_uyku=-0.3, t_kopek=-0.3, t_sarmasik='tam', ac=ac),
                     A(['309 YIL', '*UYUMUŞLARDI!*'], 480, -0.2, 112, ac, sfx='whoosh'),
                     chip(f'{DIZI} • YEDİ UYURLAR 3', ac, 1445, T.kel(0, 'Anadolu'))]),
        Scene(d[1], [bizans_saray_dyn(0.0, 1300, t_kral=T.kel(1, 'hükümdarın')),
                     kisi_dyn(720, 1370, 1.3, GENC_RENK[1], 0.0, kol=0.55),
                     B(['“*Hazine* mi buldun?”'], 420, T.kel(1, 'hazine'), 60, ac),
                     sikke_dyn(540, 600, 90, T.kel(1, 'Yemliha'))]),
        Scene(d[2], [bizans_saray_dyn(0.0, 1300, t_kral=0.0),
                     kisi_dyn(720, 1370, 1.3, GENC_RENK[1], 0.0, kol=0.3),
                     B(['Dakyanus *çoktan* ölmüştü'], 420, 0.0, 56, ac),
                     M('Yeni hükümdar adil biriydi', 580, T.kel(2, 'Yeni'), 42)]),
        Scene(d[3], [magara_dyn(0.0, 1150, t_gencler=0.0, t_kopek=0.0, t_sarmasik='tam', t_uyan=-1.0, ac=ac),
                     kisi_dyn(130, 1450, 1.05, (120, 36, 60), 0.1, tip='kral', kol=0.6),
                     B(['Herkes mağaraya *gitti*'], 400, 0.0, 54, ac),
                     counter(lambda v: f'{int(v)} YIL', 309, 560, T.kel(3, 'üç yüz'), 1.0, 116, ac, sfx='ding')]),
        Scene(d[4], [magara_dyn(0.0, 1150, t_gencler=0.0, t_uyku=T.kel(4, 'uykuya'), t_kopek=0.0, t_sarmasik='tam', ac=ac),
                     B(['Son kez, *huzurla*…'], 420, T.kel(4, 'Sonra'), 60, ac),
                     M('Oraya bir mabet yapıldı', 570, T.kel(4, 'mabet'), 42)]),
        Scene(d[5], [magara_dyn(0.0, 1190, t_sarmasik='tam', ac=ac),
                     chip('BUGÜN ANADOLU’DA', ac, 400, 0.0),
                     B('*Efes*', 520, T.kel(5, 'Efes'), 62, ac, x=250),
                     B('*Tarsus*', 520, T.kel(5, 'Tarsus'), 62, ac, x=540),
                     B('*Afşin*', 520, T.kel(5, 'Afşin'), 62, ac, x=830),
                     M('Yedi Uyurlar mağarası diye bilinen yerler', 620, T.kel(5, 'Yedi'), 38),
                     El(follow_btn(), 540, 1440, T.kel(5, 'takip'), 'pop', idle='pulse', sfx='pop')]),
    ]
    return Video(BOLUM['kimlik'], 'Yedi Uyurlar 3', ('#0A0716', '#24183A'), ('#4B3A8C', '#7A62C9', '#C9A24A'), ac, s,
                 {'bpm': 80, 'chords': [[45, 48, 52], [41, 45, 48], [43, 47, 50], [40, 43, 47]]})
