# Anadolu Efsaneleri — Erciyes ile Ali Dağı (3 bölüm), 3. bölüm (son): Ali Baba ile Hasan Baba
# Kaynaklar: Kayseri Anadolu Haber (H. Urfalıer, 4.7.2023: Ali Dağı'nda Ali Baba, Hasan Dağı'nda Hasan Baba; ağustosta erimeyen kar,
#            mendili yakmayan kor). Aksaray anlatımında Ali Baba dağda değil, hamamda çalışan bir derviştir (Gezimanya, Hasan Dağı).
# Ali Dağı bugün: Yamaç Paraşütü Dünya Kupası 2004 ve 2007 (Airtribune, Ali Dağı Open 2017, Talas Belediyesi).
from kit import *

BOLUM = dict(
    kimlik='efs13_erciyes3',
    zaman='2026-12-19 12:30',
    baslik='Erciyes ile Ali Dağı 3. bölüm: Yanmayan mendil',
    ses='Puck',
    hiz=1.12,
    satirlar=[
        'Bu mendil kor taşıdı ama yanmadı! Anadolu Efsaneleri: Erciyes ile Ali Dağı, üçüncü bölüm.',
        'Anlatıya göre Erciyes’in iki kardeşi var: Ali Dağı ve Hasan Dağı. Birinde Ali Baba yaşar, ötekinde Hasan Baba.',
        'Hasan Baba, ağustos sıcağında mendiline kar doldurur. Dostuna gider, kar hiç erimez.',
        'Ali Baba da mendiline kızgın kor koyup ona gider. Mendil ne yanar, ne sararır.',
        'Çünkü anlatıya göre ikisi de ermiştir. Saatlerce sohbet ederler.',
        'Bugün Ali Dağı’ndan yamaç paraşütleri uçuyor. Dünya Kupası iki kez buraya geldi. Yeni efsane yarın, takip et!',
    ],
    ek={3: 0.2, 4: 0.3},
    aciklama='''Bu mendil kor taşıdı ama yanmadı! 🔥❄️ Anadolu Efsaneleri: Erciyes ile Ali Dağı — son bölüm

Anlatıya göre Erciyes’in iki kardeş dağı var: Ali Dağı ve Hasan Dağı. Birinde Ali Baba, ötekinde Hasan Baba yaşar. Hasan Baba, ağustos sıcağında mendiline kar doldurup dostuna gider; kar hiç erimez. Ali Baba da dağındaki hiç sönmeyen ateşten kızgın korları mendiline koyup Hasan Baba’yı ziyaret eder; mendil ne yanar ne sararır. Çünkü ikisi de erenlerdendir. Buluşunca saatlerce sohbet ederler.

📖 Bu, halk arasında anlatılan bir efsane. Aksaray’daki anlatımda Ali Baba dağda değil, bir hamamda çalışan derviştir.
🪂 Kayseri’nin Talas ilçesindeki Ali Dağı, bugün Türkiye’nin önemli yamaç paraşütü merkezlerinden. 2004 ve 2007’de Yamaç Paraşütü Dünya Kupası yarışlarına ev sahipliği yaptı.

Yeni efsane yarın 12:30’da! Önceki bölümler profilde 👆
Takip et: @hertelden.60snbilgi''',
    etiketler=['#alidağı', '#anadoluefsaneleri', '#efsane', '#kayseri', '#hertelden'],
    ilk_yorum='Sıradaki efsane: Akdamar ve Tamara! Ali Dağı’na çıkan ya da oradan uçan var mı?',
)

ALI, HASAN = (124, 74, 52), (64, 98, 122)  # hırka renkleri


def kur(T):
    ac = '#FF9A62'
    d = T.d
    s = [
        Scene(d[0], [mendil_dyn(540, 1080, 1.75, -0.5, ic='kor', ac=ac),
                     A(['KOR TAŞIDI,', '*YANMADI!*'], 500, -0.2, 124, ac, sfx='whoosh'),
                     chip(f'{DIZI} • ERCİYES 3', ac, 1445, T.kel(0, 'Anadolu'))]),
        Scene(d[1], [kardes_daglar_dyn(0.0, base=1330, t_ali=T.kel(1, 'Ali Dağı'), t_hasan=T.kel(1, 'Hasan Dağı')),
                     B(['Erciyes’in *iki kardeşi*'], 430, 0.0, 60, ac),
                     M('Ali Dağı', 1385, T.kel(1, 'Ali Dağı'), 44, x=270),
                     M('Hasan Dağı', 1385, T.kel(1, 'Hasan Dağı'), 44, x=800),
                     dervis_dyn(270, 1060, 0.95, T.kel(1, 'Ali Baba'), hirka=ALI),
                     dervis_dyn(745, 985, 0.95, T.kel(1, 'Hasan Baba'), hirka=HASAN)]),
        Scene(d[2], [yol_dyn(0.0, base=1330, sahne='yaz'),
                     dervis_dyn(930, 1430, 1.6, 0.0, hirka=HASAN, tasi='kar', t_tasi=T.kel(2, 'mendiline'), yon=-1,
                                yuru=(400, T.kel(2, 'Dostuna'), 2.2)),
                     chip('AĞUSTOS SICAĞI', ac, 400, T.kel(2, 'ağustos')),
                     B(['Mendilinde *kar* var'], 510, T.kel(2, 'mendiline'), 58, ac),
                     A('*HİÇ ERİMEZ!*', 630, T.kel(2, 'hiç'), 92, ac, sfx='ding')]),
        Scene(d[3], [yol_dyn(0.0, base=1330, sahne='kis'),
                     dervis_dyn(150, 1430, 1.6, 0.0, hirka=ALI, tasi='kor', t_tasi=T.kel(3, 'mendiline'), yon=1,
                                yuru=(620, T.kel(3, 'ona'), 2.2)),
                     B(['Onun mendilinde *kor* var'], 430, T.kel(3, 'mendiline'), 58, ac),
                     A(['NE YANAR,', '*NE SARARIR!*'], 600, T.kel(3, 'Mendil ne'), 92, ac, sfx='ding')]),
        Scene(d[4], [sohbet_dyn(0.0, base=1300, ac=ac),
                     B(['İkisi de *ermiş*'], 440, T.kel(4, 'ikisi'), 64, ac),
                     M('Saatlerce sohbet ederler', 550, T.kel(4, 'Saatlerce'), 44)]),
        Scene(d[5], [parasut_dyn(0.0, base=1210, ac=ac),
                     chip('ALİ DAĞI • TALAS, KAYSERİ', ac, 390, 0.0),
                     B(['Yamaç Paraşütü *Dünya Kupası*'], 490, T.kel(5, 'Dünya'), 50, ac),
                     M('2004 ve 2007', 570, T.kel(5, 'iki kez'), 44),
                     El(follow_btn(), 540, 1400, T.kel(5, 'takip'), 'pop', idle='pulse', sfx='pop')]),
    ]
    return Video(BOLUM['kimlik'], 'Erciyes ile Ali Dağı 3', ('#0C1020', '#2A1A30'), ('#3B4C8C', '#B5553A', '#E9D8C4'), ac, s,
                 {'bpm': 84, 'chords': [[45, 48, 52], [43, 47, 50], [41, 45, 48], [40, 44, 47]]})
