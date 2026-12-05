from kit import *

BOLUM = dict(
    kimlik='il01_adana',
    zaman='2026-12-07 20:30',
    baslik='01 Adana: James Bond’un köprüsü',
    satirlar=[
        'Plaka sıfır bir: Adana! James Bond filminin meşhur tren sahnesi burada çekildi.',
        'Adana adı çok eski: Hitit tabletlerinde Adaniya diye geçiyor. Yani yaklaşık üç bin beş yüz yıllık bir isim.',
        'Şehrin simgesi Taşköprü, Roma döneminden kalma ve dünyada hâlâ kullanılan en eski köprülerden biri. Bugün üzerinden yayalar ve bisikletliler geçiyor.',
        'Karaisalı’daki Varda Köprüsü ise bin dokuz yüz on ikide demiryolu için yapıldı. Yüksekliği tam doksan sekiz metre.',
        'İşte James Bond’un Skyfall filmindeki tren kovalamacası bu köprüde çekildi.',
        'Ve tabii Adana kebabı! Coğrafi işaretle tescilli. Adana şalgamı da öyle!',
        'Sıradaki il: sıfır iki, Adıyaman. Senin ilin kaçıncı sırada? Yorumlara yaz!',
    ],
    ek={4: 1.0},
    aciklama='''Plaka 01: Adana! 🇹🇷 James Bond filminin meşhur tren sahnesi burada çekildi 🎬

📜 Adana adı Hitit tabletlerinde “Adaniya” olarak geçiyor; yaklaşık 3.500 yıllık bir isim.
🌉 Şehrin simgesi Taşköprü, Roma döneminden kalma ve dünyada hâlâ kullanılan en eski köprülerden biri. Bugün üzerinden yayalar ve bisikletliler geçiyor.
🚂 Karaisalı’daki Varda Köprüsü 1912’de demiryolu için yapıldı: 98 metre yükseklik, yaklaşık 172 metre uzunluk. James Bond’un Skyfall (2012) filmindeki tren kovalamacası bu köprüde çekildi.
🌶️ Adana kebabı ve Adana şalgamı coğrafi işaretle tescilli.

Sıradaki il: 02 Adıyaman. Senin ilin kaçıncı sırada? Yorumlara yaz 👇
Takip et: @hertelden.60snbilgi''',
    etiketler=['#adana', '#plakaplakatürkiye', '#türkiye', '#vardaköprüsü', '#hertelden'],
    ilk_yorum='Varda Köprüsü’ne halk arasında “Alman Köprüsü” de deniyor. Gidip gören var mı?',
)


def kur(T):
    c = dict(h=T.kel(0, 'James'),
             n1=T.kel(1, 'Hitit'), n2=T.kel(1, 'yaklaşık'),
             t1=T.kel(2, 'dünyada'), t2=T.kel(2, 'Bugün'), walk=T.kel(2, 'Bugün'),
             v2=T.kel(3, 'demiryolu'), m=T.kel(3, 'Yüksekliği'),
             k1=T.kel(5, 'Coğrafi'), k2=T.kel(5, 'Adana şalgamı'),
             q=T.kel(6, 'Senin'), f=T.kel(6, 'Yorumlara'))
    return v_adana(T.baslangic + [T.toplam], c, BOLUM['kimlik'])
