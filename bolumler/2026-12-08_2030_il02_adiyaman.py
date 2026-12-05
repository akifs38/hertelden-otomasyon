from kit import *

BOLUM = dict(
    kimlik='il02_adiyaman',
    zaman='2026-12-08 20:30',
    baslik='02 Adıyaman: Nemrut’un dev heykelleri',
    satirlar=[
        'Plaka sıfır iki: Adıyaman! Bir dağın tepesinde iki bin yıllık dev heykeller var.',
        'Şehrin eski adı Hısn-ı Mansur, yani Mansur’un Kalesi. Bin dokuz yüz yirmi altıda adı resmen Adıyaman oldu.',
        'Nemrut Dağı’nın iki bin yüz metreyi aşan zirvesinde, Kommagene Kralı Antiokhos’un anıt mezarı var.',
        'Etrafındaki heykellerin yere düşmüş başları bile iki metreden yüksek!',
        'Nemrut Dağı, bin dokuz yüz seksen yedide UNESCO Dünya Mirası Listesi’ne girdi. Burada gün doğumu bambaşka güzel.',
        'Bir de Cendere Köprüsü var: Romalıların yaklaşık bin sekiz yüz yıl önce yaptığı bu köprünün tek kemeri otuz dört metre!',
        'Sıradaki il: sıfır üç, Afyonkarahisar. Senin ilin kaçıncı sırada? Yorumlara yaz!',
    ],
    ek={3: 0.6},
    aciklama='''Plaka 02: Adıyaman! Bir dağın tepesinde 2.000 yıllık dev heykeller var ⛰️

🏰 Şehrin eski adı Hısn-ı Mansur, yani “Mansur’un Kalesi”. 1926’da adı resmen Adıyaman oldu.
👑 Nemrut Dağı’nın 2.100 metreyi aşan zirvesinde Kommagene Kralı I. Antiokhos’un anıt mezarı var.
📏 Heykellerin yere düşmüş başları bile 2 metreden yüksek.
🌅 Nemrut Dağı 1987’de UNESCO Dünya Mirası Listesi’ne girdi; gün doğumuyla ünlü.
🌉 Romalıların yaklaşık 1.800 yıl önce yaptığı Cendere Köprüsü’nün tek kemeri 34 metre.

Sıradaki il: 03 Afyonkarahisar. Senin ilin kaçıncı sırada? Yorumlara yaz 👇
Takip et: @hertelden.60snbilgi''',
    etiketler=['#adıyaman', '#nemrutdağı', '#plakaplakatürkiye', '#türkiye', '#hertelden'],
    ilk_yorum='Nemrut’ta gün doğumunu izleyen var mı? Yorumlara yaz!',
)


def kur(T):
    c = dict(h=T.kel(0, 'Bir dağın'),
             y=T.kel(1, 'Bin dokuz'),
             a=T.kel(2, 'Kommagene'),
             m=T.kel(3, 'iki metreden') - 0.4,
             sun=T.kel(4, 'gün doğumu') - 0.3,
             m2=T.kel(5, 'tek kemeri') - 0.6,
             q=T.kel(6, 'Senin'), f=T.kel(6, 'Yorumlara'))
    return v_adiyaman(T.baslangic + [T.toplam], c, BOLUM['kimlik'])
