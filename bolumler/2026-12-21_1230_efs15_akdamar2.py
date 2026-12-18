# Anadolu Efsaneleri — Akdamar ve Tamara (3 bölüm), 2. bölüm: Sahte ışık
# Sonraki (3., son bölüm): yorgun düşen çobanın son sözü "Ah Tamara!" (yumuşak anlatılacak), Tamara da göle karışır;
#   adanın adı bu sesleniş ile anılır (halk etimolojisi). Gerçek bilgi: Akdamar Kilisesi (Kutsal Haç / Surp Haç), 915-921,
#   Vaspurakan Kralı I. Gagik, mimar Keşiş Manuel; 2007'deki restorasyondan sonra Anıt Müze.
# Kaynaklar: Türkiye Müzeleri (turkishmuseums.com, "Ah Tamara": fırtınalı gece, sahte ışık), Cumhuriyet (24.7.2022: başkeşiş
#   fırtınalı gecede fenerle kıyıya iner, sürekli yer değiştirir), Milliyet Arkeoloji (24.8.2023, aynı anlatım).
#   Anlatımlar farklı: Türkiye Müzeleri'nde başkeşiş kayıktadır, Cumhuriyet ve Milliyet'te kıyıdadır. Burada kıyı anlatımı kullanıldı.
from kit import *

BOLUM = dict(
    kimlik='efs15_akdamar2',
    zaman='2026-12-21 12:30',
    baslik='Akdamar ve Tamara 2. bölüm: Sahte ışık',
    ses='Puck',
    hiz=1.12,
    satirlar=[
        'Takip ettiği ışık sahteydi! Anadolu Efsaneleri: Akdamar ve Tamara, ikinci bölüm.',
        'Anlatıya göre başkeşiş, kızının gizli buluşmalarını öğrenir. Bu aşka son vermeye karar verir.',
        'Fırtınalı bir gece, eline bir fener alır ve adanın kıyısına iner.',
        'Çoban yine ışığa doğru yüzer. Ama ışık bir sağa, bir sola kayar.',
        'Başkeşiş durmadan yer değiştirir. Çoban dalgaların arasında yönünü kaybeder, gücü tükenir.',
        'Çoban adaya ulaşabilecek mi? Devamı yarın on iki otuzda. Kaçırmamak için takip et!',
    ],
    ek={1: 0.3, 2: 0.4, 3: 0.4, 4: 0.3},
    aciklama='''Takip ettiği ışık sahteydi! 🌩️🏮 Anadolu Efsaneleri: Akdamar ve Tamara — 2. bölüm

Anlatıya göre başkeşiş, kızı Tamara’nın genç çobanla gizlice buluştuğunu öğrenir ve bu aşka son vermeye karar verir. Fırtınalı bir gece eline bir fener alır ve adanın kıyısına iner. Çoban her zamanki gibi ışığa doğru yüzer. Ama ışık bir sağa, bir sola kayar; çünkü başkeşiş durmadan yer değiştirmektedir. Dalgaların arasında yönünü kaybeden çobanın gücü tükenmeye başlar…

📖 Bu, Van’da anlatılan en ünlü halk efsanelerinden biri. Ayrıntıları anlatıma göre değişir: kimine göre başkeşiş fenerini kıyıda, kimine göre bir kayıktan sallar.

Çoban adaya ulaşabilecek mi? Son bölüm yarın 12:30’da 👀
Önceki bölümler profilde 👆
Takip et: @hertelden.60snbilgi''',
    etiketler=['#akdamar', '#anadoluefsaneleri', '#efsane', '#van', '#hertelden'],
    ilk_yorum='Sence çoban adaya ulaşabilecek mi? Tahminini yorumlara yaz!',
)


def kur(T):
    ac = '#5AD9E6'
    d = T.d
    s = [
        Scene(d[0], [firtina_dyn(-0.3, t_kesis=-1.0, fener=(-1.0, 130, 2.2), yuzen=(-1.0, 300, 1320, 1.45, 0.4), simsek=(0.5,), ac=ac),
                     A(['O IŞIK', '*SAHTEYDİ!*'], 505, -0.2, 120, ac, sfx='whoosh'),
                     chip(f'{DIZI} • AKDAMAR 2', ac, 1445, T.kel(0, 'Anadolu'))]),
        Scene(d[1], [ada_aksam_dyn(0.0, base=1330, t_kesis=0.05, t_kiz=T.kel(1, 'kızının')),
                     B(['Başkeşiş *her şeyi* öğrenir'], 430, T.kel(1, 'başkeşiş'), 58, ac),
                     M('Bu aşka son vermeye karar verir', 545, T.kel(1, 'son'), 44)]),
        Scene(d[2], [firtina_dyn(0.0, t_kesis=T.kel(2, 'fener'), simsek=(T.kel(2, 'Fırtınalı') + 0.1,), ac=ac),
                     B(['*Fırtınalı* bir gece'], 430, 0.0, 62, ac),
                     M('Başkeşiş fenerle kıyıya iner', 545, T.kel(2, 'fener'), 46)]),
        Scene(d[3], [firtina_dyn(0.0, t_kesis=-1.0, fener=(T.kel(3, 'Ama'), 130, 2.4), yuzen=(-1.0, 300, 1320, 1.45, 0.15), ac=ac),
                     M('Çoban yine ışığa doğru yüzer', 410, 0.0, 46),
                     A(['BİR SAĞA,', '*BİR SOLA!*'], 570, T.kel(3, 'sağa'), 92, ac, sfx='whoosh')]),
        Scene(d[4], [firtina_dyn(0.0, t_kesis=-1.0, fener=(-2.0, 140, 3.2), yuzen=(-1.0, 300, 1320, 1.45, 1.0),
                                 simsek=(T.kel(4, 'yönünü'),), ac=ac),
                     M('Başkeşiş durmadan yer değiştirir', 410, 0.1, 46),
                     A(['YÖNÜNÜ', '*KAYBEDER!*'], 570, T.kel(4, 'yönünü'), 96, ac, sfx='thump')]),
        hikaye_cta(d[5], ac, ['ADAYA', '*ULAŞABİLECEK Mİ?*'], 0.0, T.kel(5, 'takip')),
    ]
    return Video(BOLUM['kimlik'], 'Akdamar ve Tamara 2', ('#080A20', '#182A5C'), ('#2A3F9C', '#1E8FA8', '#6E4BB0'), ac, s,
                 {'bpm': 82, 'chords': [[45, 48, 52], [41, 45, 48], [48, 52, 55], [43, 47, 50]]})
