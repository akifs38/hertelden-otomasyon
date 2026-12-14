# Anadolu Efsaneleri — Erciyes ile Ali Dağı (3 bölüm), 1. bölüm
# Plan: 1-2. bölüm "Er ile Cis" (Erciyes'in adıyla ilgili efsane: Ercişler beyinin kızı Cis, yiğit Er, zirvedeki
#       ejderha, beyaz gelinlik = karlı zirve). 3. bölüm Ali Dağı: Ali Baba ile Hasan Baba (mendilde kar ve köz, dostluk).
# Kaynaklar: Kayseri Anadolu Haber (6.10.2024, "Kayseri'nin efsaneleri"; H. Urfalıer, 4.7.2023), yerelrehber.com (Erciyes Dağı).
from kit import *

BOLUM = dict(
    kimlik='efs11_erciyes1',
    zaman='2026-12-17 12:30',
    baslik='Erciyes ile Ali Dağı 1. bölüm: Beyin şartı',
    ses='Puck',
    hiz=1.12,
    satirlar=[
        'Bir ejderhayı öldürmeden bu kızla evlenemezdi! Anadolu Efsaneleri: Erciyes ile Ali Dağı, birinci bölüm.',
        'Anlatıya göre eskiden Kayseri’de Ercişler kabilesi yaşardı. Beylerinin Cis adında güzel bir kızı vardı.',
        'Bir gün uzaklardan Er adında bir yiğit gelir ve Cis’e gönlünü kaptırır.',
        'Bey bir şart koşar: Dağdaki alev kusan ejderhayı öldür, kızım senin olsun!',
        'Er, Cis’e beyaz bir gelinlik verir: Dönersem giy bunu! Ve yola çıkar.',
        'Peki Er o dağdan dönebilecek miydi? Devamı yarın on iki otuzda. Kaçırmamak için takip et!',
    ],
    ek={1: 0.3, 3: 0.4, 4: 0.4},
    aciklama='''Bir ejderhayı öldürmeden bu kızla evlenemezdi! 🐉🏔️ Anadolu Efsaneleri: Erciyes ile Ali Dağı — 1. bölüm

Anlatıya göre eskiden Kayseri’de Ercişler kabilesi yaşardı. Beylerinin Cis adında çok güzel bir kızı vardı. Bir gün uzaklardan Er adında bir yiğit gelir ve Cis’e gönlünü kaptırır. Bey bir şart koşar: “Karşı dağın tepesinde alev kusan bir ejderha var. Onu öldür, kızım senin olsun!” Er, Cis’e beyaz bir gelinlik verir: “Dönersem giy bunu!” Ve dağın yolunu tutar…

📖 Bu, Erciyes Dağı’nın adıyla ilgili anlatılan halk efsanelerinden biri. Yiğidin adı ve hikâyenin ayrıntıları anlatıma göre değişir.

Er o dağdan dönebilecek mi? 2. bölüm yarın 12:30’da 👀
Önceki bölümler profilde 👆
Takip et: @hertelden.60snbilgi''',
    etiketler=['#erciyes', '#anadoluefsaneleri', '#efsane', '#kayseri', '#hertelden'],
    ilk_yorum='Sence Er ejderhayı yenebilecek mi? Tahminini yorumlara yaz!',
)


def kur(T):
    ac = '#FF9A62'
    d = T.d
    s = [
        Scene(d[0], [erciyes_dyn(-0.3, cy=1330, peak=860, t_ejder=-0.3, t_ates=-0.3, ac=ac),
                     A(['ÖNCE EJDERHAYI', '*ÖLDÜRECEKSİN!*'], 460, -0.2, 104, ac, sfx='whoosh'),
                     chip(f'{DIZI} • ERCİYES 1', ac, 1445, T.kel(0, 'Anadolu'))]),
        Scene(d[1], [oba_dyn(0.0, base=1330),
                     chip('ÇOK ESKİDEN', ac, 400, 0.0),
                     B(['*Ercişler* kabilesi'], 520, T.kel(1, 'Ercişler'), 62, ac),
                     figur_dyn(780, 1450, 1.25, T.kel(1, 'Beylerinin'), tur='bey'),
                     figur_dyn(400, 1450, 1.15, T.kel(1, 'Cis'), tur='cis'),
                     M('Beyin güzel kızı: Cis', 630, T.kel(1, 'Cis'), 44)]),
        Scene(d[2], [oba_dyn(0.0, base=1330),
                     figur_dyn(300, 1450, 1.15, 0.0, tur='cis'),
                     figur_dyn(1180, 1450, 1.25, 0.0, tur='yigit', yuru=(720, 0.05, 1.6)),
                     B(['Uzaklardan bir yiğit: *Er*'], 460, T.kel(2, 'Er adında'), 58, ac),
                     E('\U0001F496', 940, 120, T.kel(2, 'gönlünü'), x=510, sfx='pop'),
                     M('Cis’e gönlünü kaptırdı', 570, T.kel(2, 'gönlünü'), 42)]),
        Scene(d[3], [erciyes_dyn(0.0, cy=1330, peak=880, t_ejder=T.kel(3, 'alev'), t_ates=T.kel(3, 'kusan'), ac=ac),
                     figur_dyn(190, 1470, 1.3, 0.0, tur='bey'),
                     chip('BEYİN ŞARTI', ac, 390, 0.0),
                     A(['EJDERHAYI ÖLDÜR,', '*KIZIM SENİN!*'], 545, T.kel(3, 'öldür'), 88, ac, sfx='whoosh')]),
        Scene(d[4], [oba_dyn(0.0, base=1330),
                     figur_dyn(250, 1450, 1.15, 0.0, tur='cis'),
                     figur_dyn(820, 1450, 1.25, 0.0, tur='yigit', yuru=(1260, T.kel(4, 'yola'), 1.4)),
                     gelinlik_dyn(540, 905, 0.9, T.kel(4, 'gelinlik'), ac=ac),
                     B(['“Dönersem *giy* bunu”'], 450, T.kel(4, 'Dönersem'), 60, ac),
                     M('Ve dağın yolunu tuttu…', 560, T.kel(4, 'yola'), 42)]),
        hikaye_cta(d[5], ac, ['ER DAĞDAN', '*DÖNEBİLECEK Mİ?*'], 0.0, T.kel(5, 'takip')),
    ]
    return Video(BOLUM['kimlik'], 'Erciyes ile Ali Dağı 1', ('#0C1020', '#2A1A30'), ('#3B4C8C', '#B5553A', '#E9D8C4'), ac, s,
                 {'bpm': 84, 'chords': [[45, 48, 52], [43, 47, 50], [41, 45, 48], [40, 44, 47]]})
