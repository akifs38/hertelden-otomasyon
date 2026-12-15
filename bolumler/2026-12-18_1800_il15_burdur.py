from belgesel import *

# Fotoğraflar: Wikimedia Commons (lisans ve yazar açıklamaya otomatik eklenir)
KANCA = 'File:SaldaLake7.jpg'
SEHIR = 'File:Burdur manzara - panoramio.jpg'
INSUYU1 = 'File:İnsuyu3.jpg'
INSUYU2 = 'File:İnsuyu2.jpg'
INSUYU3 = 'File:İnsuyu1.jpg'
ORDEK1 = 'File:White-headed duck - witkopeend - Oxyura leucocephala.jpg'
ORDEK2 = 'File:White-headed Duck (Oxyura leucocephala) RWD1.jpg'
GOL1 = 'File:Elmas göl.jpg'
GOL2 = 'File:Burdur gölü ve su.jpg'
STADYUM = 'File:Kibyra Stadium 9828.jpg'
MEDUSA = 'File:Medusa mosaic of Kibyra.jpg'
ODEON = 'File:Kibyra Odeon 9954.jpg'
CESME1 = 'File:Sagalassos Antonine Fountain in 2012 2684.jpg'
CESME2 = 'File:Sagalassos Antik Kenti 014.jpg'
CESME3 = 'File:Sagalassos Antonine Fountain aedicula roof in 2012 2703.jpg'
CESME_SU = 'File:Sagalassos Antonine Fountain in 2012 2687.jpg'
SALDA1 = 'File:Salda Gölü bölgesi.jpg'
SALDA2 = 'File:An Extraterrestrial Lake Salda.jpg'
JEZERO = 'File:Jezero Crater delta ESA23163264.jpeg'
ROVER = "File:PIA24836 Perseverance's Selfie at Rochette.jpg"
KAPANIS = 'File:Salda Gölü Tabiat Parkı.jpg'

BOLUM = dict(
    kimlik='il15_burdur',
    zaman='2026-12-18 18:00',
    baslik='15 Burdur: Bu göl neden Mars’a benziyor?',
    bicim='belgesel',
    ses='Puck',
    hiz=1.08,
    stil='',
    plaka='15',
    il='Burdur',
    renk='#3FE0E8',
    sonraki=('16', 'Bursa'),
    vuruslar=[
        Vurus('Bu göl neden Mars’a benziyor? Cevabı videonun sonunda.',
              kanca=['BU GÖL NEDEN', '*MARS’A BENZİYOR?*'], kanca_y=1180,
              gorsel=[Foto(KANCA, odak=(0.62, 0.45), zoom=(1.0, 1.10))]),
        Vurus('Plaka on beş, Burdur. İşte bilmediğin beş şey.',
              harita=True,
              gorsel=[Foto(SEHIR, odak=(0.33, 0.5), zoom=(1.0, 1.1), kel='İşte')]),
        Vurus('Bir. İnsuyu, Türkiye’nin turizme açılan ilk mağarası olarak biliniyor. '
              'Uzunluğu beş yüz doksan yedi metre.',
              baslik='Turizmin ilk mağarası',
              gorsel=[Foto(INSUYU1, odak=(0.6, 0.45), zoom=(1.0, 1.1)),
                      Konum('İnsuyu Mağarası', 37.6597, 30.3747, kel='Türkiye’nin'),
                      Foto(INSUYU2, odak=(0.52, 0.5), zoom=(1.0, 1.12), kel='ilk'),
                      Foto(INSUYU3, odak=(0.5, 0.45), zoom=(1.0, 1.12), kel='Uzunluğu')],
              sayi=Sayi(597, 'yer altında', kel='beş yüz', sonek=' m')),
        Vurus('İki. Dünyadaki dikkuyruk ördeklerinin yüzde yetmişi, bir zamanlar kışı Burdur Gölü’nde geçirirdi. '
              'Göl küçüldükçe ördekler de azaldı.',
              baslik='Ördeklerin kışlık evi',
              gorsel=[Foto(ORDEK1, odak=(0.62, 0.55), zoom=(1.0, 1.1)),
                      Foto(ORDEK2, odak=(0.68, 0.5), zoom=(1.0, 1.1), kel='dikkuyruk'),
                      Foto(GOL1, odak=(0.47, 0.5), zoom=(1.0, 1.12), kel='yüzde'),
                      Foto(GOL2, odak=(0.5, 0.5), zoom=(1.0, 1.12), kel='Göl küçüldükçe')],
              sayi=Sayi(70, 'dikkuyruk nüfusunun', kel='yüzde', onek='%')),
        Vurus('Üç. Gladyatörler şehri Kibyra’nın müzik evinde, zeminde renkli mermerden bir Medusa var. '
              'Donmasın diye her kış üstü örtülüyor.',
              baslik='Mermerden Medusa',
              gorsel=[Foto(STADYUM, odak=(0.5, 0.45), zoom=(1.0, 1.1)),
                      Konum('Kibyra', 37.1600, 29.4894, kel='Kibyra’nın'),
                      Foto(MEDUSA, odak=(0.5, 0.45), zoom=(1.0, 1.12), kel='zeminde'),
                      Foto(ODEON, odak=(0.55, 0.5), zoom=(1.0, 1.12), kel='Donmasın')]),
        Vurus('Ama asıl sürpriz sonda. Dört. Sagalassos’taki bin sekiz yüz yıllık çeşme, depremde üç bin beş yüz '
              'parçaya ayrıldı. Sonra yeniden birleştirildi ve suyu tekrar akıyor.',
              baslik='Yeniden akan çeşme',
              gorsel=[Foto(CESME1, odak=(0.3, 0.5), zoom=(1.0, 1.1)),
                      Konum('Sagalassos', 37.6780, 30.5190, kel='Sagalassos’taki'),
                      Foto(CESME2, odak=(0.5, 0.45), zoom=(1.0, 1.1), kel='çeşme'),
                      Foto(CESME3, odak=(0.5, 0.45), zoom=(1.0, 1.12), kel='parçaya'),
                      Foto(CESME_SU, odak=(0.5, 0.55), zoom=(1.0, 1.12), kel='Sonra')],
              sayi=Sayi(3500, 'parçadan birleştirildi', kel='üç bin')),
        Vurus('Ve beş. NASA’ya göre Salda, Mars’taki Jezero Krateri’ne benzeyen mineral ve deltalara sahip, bilinen tek göl. '
              'Mars’ta yaşam izi arayan ekipten bilim insanları, önce buraya geldi.',
              baslik='Mars’a benzeyen göl',
              gorsel=[Foto(SALDA1, odak=(0.5, 0.5), zoom=(1.0, 1.08)),
                      Konum('Salda Gölü', 37.5500, 29.6800, kel='NASA’ya'),
                      Foto(JEZERO, odak=(0.42, 0.45), zoom=(1.0, 1.12), kel='Mars’taki'),
                      Foto(SALDA2, odak=(0.5, 0.5), zoom=(1.0, 1.12), kel='mineral'),
                      Foto(ROVER, odak=(0.72, 0.5), zoom=(1.0, 1.1), kel='arayan'),
                      Foto(KANCA, odak=(0.62, 0.45), zoom=(1.04, 1.14), kel='önce')],
              sayi=Sayi(yazi='TEK GÖL', etiket='NASA’ya göre', kel='bilinen')),
        Vurus('Burdurlu bir arkadaşına gönder, bakalım biliyor mu? Yarın plaka on altı: Bursa.',
              kapanis=True,
              gorsel=[Foto(KAPANIS, odak=(0.5, 0.5), zoom=(1.0, 1.1))]),
    ],
    aciklama='''Bu göl neden Mars’a benziyor? 🔴💧 Plaka 15: Burdur!

1️⃣ İnsuyu, Türkiye’nin turizme açılan ilk mağarası olarak biliniyor (1965). Uzunluğu 597 metre. İçindeki göller kuraklık ve aşırı sulama yüzünden son yıllarda kurudu.
2️⃣ Ramsar kaydına göre dünyadaki dikkuyruk ördeklerinin %70’i kışı Burdur Gölü’nde geçiriyordu; Şubat 1991’de burada 10.927 dikkuyruk sayıldı. Göl küçüldükçe sayıları çok azaldı.
3️⃣ Gölhisar’daki Kibyra’nın odeonunda (müzik evi), zemine renkli mermer plakalarla işlenmiş bir Medusa var. Donmasın diye her kış üstü örtülüyor.
4️⃣ Ağlasun’daki Sagalassos’ta Antoninler Çeşmesi (MS 161-180) 7. yüzyıldaki depremde yıkıldı. Yaklaşık 3.500 parçası birleştirildi; 2010’dan beri suyu yeniden akıyor.
5️⃣ NASA’ya göre Salda, Mars’taki Jezero Krateri’ne benzeyen karbonat mineralleri ve deltaları olan, bilinen tek göl. Perseverance ekibinden bilim insanları, araç Mars’a inmeden önce 2019’da Salda’da İTÜ ile çalıştı.

⚠️ Salda koruma altında: kumunu, kilini almayalım; yerinde kalsın.

Burdurlu bir arkadaşına gönder, bakalım biliyor mu? 📤
Yarın: Plaka 16 Bursa. Takip et: @hertelden.60snbilgi''',
    etiketler=['#burdur', '#saldagölü', '#plakaplakatürkiye', '#türkiye', '#hertelden'],
    ilk_yorum='Burdur’da en çok nereyi görmek isterdin: Salda mı, Sagalassos mu?',
)
