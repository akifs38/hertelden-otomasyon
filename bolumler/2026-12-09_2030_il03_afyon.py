from kit import *

BOLUM = dict(
    kimlik='il03_afyon',
    zaman='2026-12-09 20:30',
    baslik='03 Afyonkarahisar: Büyük Taarruz',
    satirlar=[
        'Plaka sıfır üç: Afyonkarahisar! Kurtuluş Savaşı’nın kaderini değiştiren Büyük Taarruz burada başladı.',
        'İsmi üç kelimeden oluşuyor: afyon yani haşhaş, kara, ve hisar yani kale.',
        'Şehrin ortasındaki volkanik kayanın üstündeki kale, iki yüz yirmi altı metre yükseklikte. Tarihi Hititlere kadar uzanıyor.',
        'Şehrin adı uzun yıllar sadece Afyon’du. İki bin dörtte Meclis kararıyla yeniden Afyonkarahisar oldu.',
        'Yirmi altı Ağustos bin dokuz yüz yirmi iki sabahı Kocatepe’den başlayan Büyük Taarruz, otuz Ağustos’ta zaferle sonuçlandı.',
        'Afyon; kaymağı, sucuğu ve lokumuyla da meşhur!',
        'Sıradaki il: sıfır dört, Ağrı. Senin ilin kaçıncı sırada? Yorumlara yaz!',
    ],
    ek={1: 1.2, 5: 1.0},
    aciklama='''Plaka 03: Afyonkarahisar! Kurtuluş Savaşı’nın kaderini değiştiren Büyük Taarruz burada başladı 🇹🇷

🔤 İsmi üç kelimeden oluşuyor: afyon (haşhaş) + kara + hisar (kale).
🏰 Şehrin ortasındaki volkanik kayanın üstündeki kale 226 metre yükseklikte; tarihi Hititlere kadar uzanıyor.
🪧 Şehrin adı uzun yıllar “Afyon”du; 2004’te Meclis kararıyla yeniden Afyonkarahisar oldu.
🎖️ 26 Ağustos 1922 sabahı Kocatepe’den başlayan Büyük Taarruz, 30 Ağustos’ta zaferle sonuçlandı.
😋 Kaymağı, sucuğu ve lokumuyla da meşhur.

Sıradaki il: 04 Ağrı. Senin ilin kaçıncı sırada? Yorumlara yaz 👇
Takip et: @hertelden.60snbilgi''',
    etiketler=['#afyonkarahisar', '#büyüktaarruz', '#plakaplakatürkiye', '#türkiye', '#hertelden'],
    ilk_yorum='Senin favori Afyon lezzetin hangisi: kaymak, sucuk, lokum?',
)


def kur(T):
    c = dict(h=T.kel(0, 'Büyük Taarruz'),
             words=[T.kel(1, 'afyon'), T.kel(1, 'kara'), T.kel(1, 'hisar')],
             mrg=T.son(1) + 0.15,
             m=T.kel(2, 'iki yüz'), h2=T.kel(2, 'Tarihi'),
             flip=T.kel(3, 'İki bin dörtte'),
             z=T.kel(4, 'otuz Ağustos'),
             q=T.kel(6, 'Senin'), f=T.kel(6, 'Yorumlara'))
    return v_afyon(T.baslangic + [T.toplam], c, BOLUM['kimlik'])
