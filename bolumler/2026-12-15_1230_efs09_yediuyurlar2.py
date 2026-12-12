# Anadolu Efsaneleri — Yedi Uyurlar (3 bölüm), 2. bölüm
from kit import *

BOLUM = dict(
    kimlik='efs09_yediuyurlar2',
    zaman='2026-12-15 12:30',
    baslik='Yedi Uyurlar 2. bölüm: Eski para',
    ses='Puck',
    hiz=1.12,
    satirlar=[
        'Gençler uyandı, ama dünya değişmişti! Anadolu Efsaneleri: Yedi Uyurlar, ikinci bölüm.',
        'Anlatıya göre gençler uyurken, Kıtmir mağaranın girişinde bekler. Yıllar yılları kovalar.',
        'Bir gün gençler uyanır. Sadece bir gün, belki daha az uyuduklarını sanırlar.',
        'Çok acıkmışlardır. İçlerinden Yemliha, cebindeki gümüş paralarla şehre ekmek almaya iner.',
        'Ama şehir tanınmayacak hâldedir. Fırıncı, uzatılan eski parayı görünce şaşkına döner.',
        'Peki gençler kaç yıl uyumuştu? Devamı yarın on iki otuzda. Kaçırmamak için takip et!',
    ],
    ek={1: 0.4, 4: 0.5},
    aciklama='''Gençler uyandı ama dünya değişmişti! 😴⏳ Anadolu Efsaneleri: Yedi Uyurlar — 2. bölüm

Anlatıya göre gençler mağarada uyurken köpekleri Kıtmir girişte bekler; yıllar yılları kovalar. Bir gün gençler uyanır ve yalnızca bir gün, belki daha az uyuduklarını sanırlar. Çok acıkmışlardır. İçlerinden Yemliha, cebindeki gümüş paralarla şehre ekmek almaya iner. Ama şehir tanınmayacak hâldedir. Fırıncı, uzatılan eski parayı görünce şaşkına döner…

Gençler kaç yıl uyumuştu? Son bölüm yarın 12:30’da 👀
Önceki bölümler profilde 👆
Takip et: @hertelden.60snbilgi''',
    etiketler=['#yediuyurlar', '#anadoluefsaneleri', '#efsane', '#efes', '#hertelden'],
    ilk_yorum='Sence gençler kaç yıl uyudu? Tahminini yorumlara yaz!',
)


def kur(T):
    ac = '#B9A7FF'
    d = T.d
    s = [
        Scene(d[0], [magara_dyn(-0.3, 1110, t_gencler=-0.3, t_kopek=-0.3, t_sarmasik='tam', t_uyan=-1.0, ac=ac),
                     A(['UYANDILAR AMA', '*DÜNYA DEĞİŞMİŞTİ!*'], 480, -0.2, 104, ac, sfx='whoosh'),
                     chip(f'{DIZI} • YEDİ UYURLAR 2', ac, 1445, T.kel(0, 'Anadolu'))]),
        Scene(d[1], [magara_dyn(0.0, 1150, t_gencler=0.0, t_uyku=0.0, t_kopek=T.kel(1, 'Kıtmir'),
                                t_gunler=T.kel(1, 'Yıllar'), t_sarmasik=T.kel(1, 'Yıllar'), ac=ac),
                     B(['*Kıtmir* nöbette'], 400, T.kel(1, 'Kıtmir'), 56, ac)]),
        Scene(d[2], [magara_dyn(0.0, 1150, t_gencler=0.0, t_uyku=0.0, t_kopek=0.0, t_sarmasik='tam',
                                t_uyan=T.kel(2, 'uyanır'), ac=ac),
                     B(['“Bir gün mü', '*uyuduk?*”'], 470, T.kel(2, 'Sadece'), 60, ac)]),
        Scene(d[3], [M('Çok acıkmışlardı…', 450, 0.0, 44),
                     kisi_dyn(540, 1380, 1.6, GENC_RENK[1], 0.0, kol=0.3),
                     B(['*Yemliha* şehre indi'], 560, T.kel(3, 'Yemliha'), 56, ac),
                     sikke_dyn(540, 800, 150, T.kel(3, 'gümüş'), yan=[(360, 930, 56, 0.3), (720, 940, 50, 0.45)]),
                     E('\U0001F35E', 1180, 150, T.kel(3, 'ekmek'), x=830, sfx='pop')]),
        Scene(d[4], [firin_dyn(0.0, 1320, t_yemliha=0.0, t_para=T.kel(4, 'parayı'), t_soru=T.kel(4, 'şaşkına'), ac=ac),
                     B(['Şehir *tanınmayacak* hâldeydi'], 430, 0.0, 54, ac),
                     M('Fırıncı eski parayı gördü', 600, T.kel(4, 'Fırıncı'), 42)]),
        hikaye_cta(d[5], ac, ['KAÇ YIL', '*UYUMUŞLARDI?*'], 0.0, T.kel(5, 'takip')),
    ]
    return Video(BOLUM['kimlik'], 'Yedi Uyurlar 2', ('#0A0716', '#24183A'), ('#4B3A8C', '#7A62C9', '#C9A24A'), ac, s,
                 {'bpm': 80, 'chords': [[45, 48, 52], [41, 45, 48], [43, 47, 50], [40, 43, 47]]})
