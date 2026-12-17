# Anadolu Efsaneleri — Akdamar ve Tamara (3 bölüm), 1. bölüm: Fener ışığı
# Plan: 2. bölüm: fırtınalı gecede başkeşişin feneri (yer değiştiren ışık, genç yönünü şaşırır). 3. bölüm (son): "Ah Tamara!" seslenişi,
#       adanın adı, Surp Haç Kilisesi (915-921, Kral I. Gagik, mimar Keşiş Manuel), 2007'den beri Anıt Müze. Son yumuşak anlatılacak.
# Kaynaklar: Türkiye Müzeleri (turkishmuseums.com, "Ah Tamara"), Cumhuriyet (24.7.2022), Milliyet Arkeoloji (24.8.2023),
#            Demir 2024 (DergiPark; efsanenin varyantları ve adın kökeni tartışması).
from kit import *

BOLUM = dict(
    kimlik='efs14_akdamar1',
    zaman='2026-12-20 12:30',
    baslik='Akdamar ve Tamara 1. bölüm: Fener ışığı',
    ses='Puck',
    hiz=1.12,
    satirlar=[
        'Her gece karanlık gölü yüzerek geçiyordu! Anadolu Efsaneleri: Akdamar ve Tamara, birinci bölüm.',
        'Anlatıya göre Van Gölü’ndeki bir adada, başkeşiş ve güzeller güzeli kızı Tamara yaşardı.',
        'Karşı kıyıdaki genç bir çoban, Tamara’ya gönlünü kaptırır.',
        'Tamara her gece bir fener yakar. Çoban, o ışığa doğru yüzerek adaya gelir.',
        'Gün doğmadan yüzerek geri döner. Ama bir gece, başkeşiş kızının fenerini fark eder.',
        'Peki başkeşiş o fenerle ne yapacaktı? Devamı yarın on iki otuzda. Kaçırmamak için takip et!',
    ],
    ek={1: 0.3, 2: 0.4, 3: 0.4, 4: 0.3},
    aciklama='''Her gece karanlık gölü yüzerek geçiyordu! 🌊🏮 Anadolu Efsaneleri: Akdamar ve Tamara — 1. bölüm

Anlatıya göre Van Gölü’ndeki bir adada, başkeşiş ve güzelliği dillere destan kızı Tamara yaşardı. Karşı kıyıda koyunlarını otlatan genç bir çoban, Tamara’ya gönlünü kaptırır. Tamara her gece kıyıda bir fener yakar; çoban o ışığa doğru yüzerek adaya gelir, gün doğmadan yine yüzerek geri döner. Ama bir gece başkeşiş, kızının fenerini fark eder…

📖 Bu, Van’da anlatılan en ünlü halk efsanelerinden biri. Ayrıntıları anlatıma göre değişir.

Başkeşiş o fenerle ne yapacak? 2. bölüm yarın 12:30’da 👀
Önceki bölümler profilde 👆
Takip et: @hertelden.60snbilgi''',
    etiketler=['#akdamar', '#anadoluefsaneleri', '#efsane', '#van', '#hertelden'],
    ilk_yorum='Sence başkeşiş o fenerle ne yapacak? Tahminini yorumlara yaz!',
)


def kur(T):
    ac = '#5AD9E6'
    d = T.d
    s = [
        Scene(d[0], [vangolu_dyn(-0.3, cy=1080, t_fener=-1.0, yuzen=[(240, 500, 1290, 1.55, -1.0, d[0] + 1.5, 1)], ac=ac),
                     A(['HER GECE GÖLÜ', '*YÜZEREK GEÇTİ!*'], 505, -0.2, 112, ac, sfx='whoosh'),
                     chip(f'{DIZI} • AKDAMAR 1', ac, 1445, T.kel(0, 'Anadolu'))]),
        Scene(d[1], [ada_aksam_dyn(0.0, base=1330, t_kesis=T.kel(1, 'başkeşiş'), t_kiz=T.kel(1, 'güzeller')),
                     chip('VAN GÖLÜ', ac, 390, T.kel(1, 'Van')),
                     B(['Bir adada *başkeşiş*', 've kızı *Tamara*'], 520, T.kel(1, 'başkeşiş'), 60, ac)]),
        Scene(d[2], [kiyi_dyn(0.0, base=1240, t_coban=0.1, t_kalp=T.kel(2, 'Tamara')),
                     B(['Karşı kıyıda', 'genç bir *çoban*'], 430, T.kel(2, 'kıyıdaki'), 60, ac),
                     M('Tamara’ya gönlünü kaptırdı', 590, T.kel(2, 'gönlünü'), 44)]),
        Scene(d[3], [vangolu_dyn(0.0, cy=1080, t_fener=T.kel(3, 'fener'),
                                 yuzen=[(-120, 420, 1290, 1.45, T.kel(3, 'Çoban'), 3.6, 1)], ac=ac),
                     B(['Tamara *fener* yakar'], 430, T.kel(3, 'fener'), 62, ac),
                     M('Çoban ışığa doğru yüzer', 540, T.kel(3, 'ışığa'), 46)]),
        Scene(d[4], [vangolu_dyn(0.0, cy=1080, t_fener=-1.0, t_kesis=T.kel(4, 'başkeşiş'),
                                 yuzen=[(420, -160, 1290, 1.45, 0.0, 3.4, -1)], ac=ac),
                     M('Gün doğmadan geri döner', 400, 0.1, 46),
                     A(['BABASI', '*FENERİ GÖRÜR!*'], 590, T.kel(4, 'başkeşiş'), 92, ac, sfx='thump')]),
        hikaye_cta(d[5], ac, ['O FENERLE', '*NE YAPACAK?*'], 0.0, T.kel(5, 'takip')),
    ]
    return Video(BOLUM['kimlik'], 'Akdamar ve Tamara 1', ('#080A20', '#182A5C'), ('#2A3F9C', '#1E8FA8', '#6E4BB0'), ac, s,
                 {'bpm': 82, 'chords': [[45, 48, 52], [41, 45, 48], [48, 52, 55], [43, 47, 50]]})
