# Anadolu Efsaneleri — Erciyes ile Ali Dağı (3 bölüm), 2. bölüm: Er ile Cis'in sonu, gelinlik = Erciyes'in karı
# Sonraki (3., son bölüm): Ali Dağı. Ali Baba ile Hasan Baba: mendilde erimeyen kar ve mendili yakmayan kor.
# Kaynaklar: Kayseri Anadolu Haber (Y. Bayazit, 9.7.2023; H. Urfalıer, 4.7.2023; S. Koşar, 6.10.2024).
# Ad bilgisi: Erciyes < Yunanca Argaios ("parlak, beyaz").
from kit import *

BOLUM = dict(
    kimlik='efs12_erciyes2',
    zaman='2026-12-18 12:30',
    baslik='Erciyes ile Ali Dağı 2. bölüm: Dağın gelinliği',
    ses='Puck',
    hiz=1.12,
    satirlar=[
        'Erciyes’in karı aslında bir gelinlik mi? Anadolu Efsaneleri: Erciyes ile Ali Dağı, ikinci bölüm.',
        'Anlatıya göre Cis, Er’i yalnız bırakamaz. Beyaz gelinliğini giyer ve peşinden dağa çıkar.',
        'Zirvede ejderha alev püskürtür. Er, Cis’i korumak için önüne geçer.',
        'İki sevgili o dağdan geri dönemez. Ama bembeyaz gelinlik, zirveden aşağı yayılır.',
        'Rivayete göre Erciyes’in karı, işte o gelinliktir. Adı da Er ile Cis’ten gelir.',
        'Peki yanındaki Ali Dağı’nda, kor taşıyan mendil neden yanmadı? Devamı yarın on iki otuzda. Kaçırmamak için takip et!',
    ],
    ek={2: 0.3, 3: 0.5, 4: 0.4},
    aciklama='''Erciyes’in karı aslında bir gelinlik mi? 👰🏔️ Anadolu Efsaneleri: Erciyes ile Ali Dağı — 2. bölüm

Anlatıya göre Cis, ejderhayla savaşmaya giden Er’i yalnız bırakamaz. Beyaz gelinliğini giyer ve peşinden dağa çıkar. Zirvede ejderha alev püskürtür; Er, Cis’i korumak için önüne geçer. İki sevgili o dağdan geri dönemez. Ama Cis’in bembeyaz gelinliği zirveden aşağı yayılır. Rivayete göre Erciyes’in karı işte o gelinliktir; dağın adı da Er ile Cis’ten gelir.

📖 Bu bir halk efsanesi; ayrıntıları anlatıma göre değişir. Dil bilginlerine göre ise Erciyes adı, Yunanca “parlak, beyaz” anlamındaki Argaios’tan geliyor. Yani iki anlatımda da işin içinde beyaz var!

Yanındaki Ali Dağı’nda kor taşıyan mendil neden yanmadı? Son bölüm yarın 12:30’da 👀
Önceki bölümler profilde 👆
Takip et: @hertelden.60snbilgi''',
    etiketler=['#erciyes', '#anadoluefsaneleri', '#efsane', '#kayseri', '#hertelden'],
    ilk_yorum='Erciyes’i hiç karlı gördün mü? Sence de gelinliğe benziyor mu?',
)


def kur(T):
    ac = '#FF9A62'
    d = T.d
    s = [
        Scene(d[0], [gelin_dag_dyn(-0.3, cy=1330, peak=900, t_yayil=-1.0, sure=2.4, ac=ac),
                     A(['ERCİYES’İN KARI', '*GELİNLİK Mİ?*'], 490, -0.2, 112, ac, sfx='whoosh'),
                     chip(f'{DIZI} • ERCİYES 2', ac, 1445, T.kel(0, 'Anadolu'))]),
        Scene(d[1], [gelin_dag_dyn(0.0, cy=1330, peak=860, t_yayil=99, korsaj=False, t_ejder=0.0, ac=ac),
                     figur_dyn(380, 1470, 1.2, 0.0, tur='yigit', yuru=(800, 0.1, 3.2)),
                     figur_dyn(-90, 1470, 1.15, T.kel(1, 'Beyaz'), tur='cis', yuru=(470, T.kel(1, 'Beyaz'), 2.6),
                               govde=(248, 249, 254)),
                     B(['Cis, Er’i *yalnız bırakmaz*'], 440, T.kel(1, 'yalnız'), 58, ac),
                     M('Beyaz gelinliğiyle peşinden gider', 550, T.kel(1, 'peşinden'), 42)]),
        Scene(d[2], [zirve_dyn(0.0, base=1350, t_ates=T.kel(2, 'alev'), t_koru=T.kel(2, 'korumak'), ac=ac),
                     chip('ZİRVEDE', ac, 390, 0.0),
                     B(['Er, Cis’in *önüne geçer*'], 520, T.kel(2, 'korumak'), 60, ac)]),
        Scene(d[3], [gelin_dag_dyn(0.0, cy=1330, peak=880, t_yayil=T.kel(3, 'bembeyaz'), sure=2.2, korsaj=False,
                                   t_yildiz=T.kel(3, 'geri'), ac=ac),
                     M('İki sevgili geri dönemedi…', 440, T.kel(3, 'geri'), 46)]),
        Scene(d[4], [gelin_dag_dyn(0.0, cy=1330, peak=900, t_yayil=-3.0, korsaj=True, ac=ac),
                     B(['Erciyes’in *karı*', '= Cis’in *gelinliği*'], 430, 0.1, 58, ac),
                     A(['ER + CİS = *ERCİYES*'], 620, T.kel(4, 'Er ile'), 92, ac, sfx='pop')]),
        hikaye_cta(d[5], ac, ['ATEŞ TAŞIYAN', 'MENDİL', '*YANMADI!*'], 0.0, T.kel(5, 'takip')),
    ]
    return Video(BOLUM['kimlik'], 'Erciyes ile Ali Dağı 2', ('#0C1020', '#2A1A30'), ('#3B4C8C', '#B5553A', '#E9D8C4'), ac, s,
                 {'bpm': 84, 'chords': [[45, 48, 52], [43, 47, 50], [41, 45, 48], [40, 44, 47]]})
