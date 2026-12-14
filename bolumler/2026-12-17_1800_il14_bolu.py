from belgesel import *

# Fotoğraflar: Wikimedia Commons (lisans ve yazar açıklamaya otomatik eklenir)
KANCA = 'File:Kitchens of Topkapı Palace.jpg'
SEHIR = 'File:TR Bolu asv2021-10 img25 Municipality Square.jpg'
ORMAN1 = 'File:Mountains and forest in Bolu in Turkey.jpg'
ORMAN2 = 'File:Bolu Yedigoller.jpg'
ORMAN3 = 'File:Bolu Dağı ve Kar.jpg'
GOLCUK = 'File:Bolu Gölcük Tabiat Parkı ve göl evi.jpg'
SULUKLU = 'File:Sülüklü Göl Tabiat Parkı 01.jpg'
SULUKLU2 = 'File:Sülüklü Göl 1.jpg'
CAMI = 'File:Mudurnu Yıldırım Bayezid Mosque in 2007 7400.jpg'
CAMI_IC = 'File:Mudurnu Yildirim Beyazit Mosque june 2019 2873.jpg'
MUDURNU = 'File:Mudurnu street view in 2019 2850.jpg'
ABANT = 'File:Bolu Nefis Abant Gölü Tabiat Parkı Manzarası.jpg'
YEDIGOL1 = 'File:Yedigöller,büyük göl.jpg'
YEDIGOL2 = 'File:Sonbaharda Yedigöller Manzarası.jpg'
MUTFAK_DIS = 'File:Exterior of the Palace Kitchens (Topkapı Palace).jpg'
KAZAN = 'File:Topkapı Palace 143.jpg'
TENCERE = 'File:An Ottoman kitchen utensil inside the Topkapi Palace Museum.jpg'
KAPANIS = 'File:Bolu Gölcük Tabiat Parkı göl evi.jpg'

BOLUM = dict(
    kimlik='il14_bolu',
    zaman='2026-12-17 18:00',
    baslik='14 Bolu: Sarayın aşçıları nereliydi?',
    bicim='belgesel',
    ses='Puck',
    hiz=1.08,
    stil='',
    plaka='14',
    il='Bolu',
    renk='#7BE495',
    sonraki=('15', 'Burdur'),
    vuruslar=[
        Vurus('Osmanlı sarayının aşçıları nereliydi? Cevabı videonun sonunda.',
              kanca=['SARAYIN AŞÇILARI', '*NERELİYDİ?*'], kanca_y=1330,
              gorsel=[Foto(KANCA, odak=(0.33, 0.45), zoom=(1.0, 1.08))]),
        Vurus('Plaka on dört: Bolu. İşte bilmediğin beş şey.',
              harita=True,
              gorsel=[Foto(SEHIR, odak=(0.45, 0.5), zoom=(1.0, 1.1), kel='İşte')]),
        Vurus('Bir. Bolu’nun yüzde altmış beşi ormanla kaplı. Bu oranla Türkiye’de dördüncü sırada.',
              baslik='Ormanlar ili',
              gorsel=[Foto(ORMAN1, odak=(0.5, 0.55), zoom=(1.0, 1.12)),
                      Foto(ORMAN2, odak=(0.5, 0.6), kel='ormanla'),
                      Foto(ORMAN3, odak=(0.45, 0.5), zoom=(1.0, 1.12), kel='Türkiye’de')],
              sayi=Sayi(65, 'ormanla kaplı', kel='yüzde', onek='%')),
        Vurus('İki. Bolu’da yaklaşık iki yüz göl ve gölet var. Bu yüzden ona göller diyarı deniyor.',
              baslik='Göller diyarı',
              gorsel=[Foto(GOLCUK, odak=(0.42, 0.5), zoom=(1.0, 1.12)),
                      Foto(SULUKLU, odak=(0.5, 0.5), kel='göl'),
                      Foto(SULUKLU2, odak=(0.6, 0.6), zoom=(1.0, 1.14), kel='diyarı')],
              sayi=Sayi(200, 'göl ve gölet', kel='iki yüz', onek='~')),
        Vurus('Üç. Mudurnu’daki Yıldırım Bayezid Külliyesi, bin üç yüz seksen ikiden kalma. '
              'Tarihî Ahi kasabası Mudurnu, UNESCO Geçici Listesi’nde.',
              baslik='Ahilerin kasabası',
              gorsel=[Konum('Mudurnu', 40.4667, 31.2000),
                      Foto(CAMI, odak=(0.42, 0.5), zoom=(1.0, 1.12), kel='Külliyesi'),
                      Foto(CAMI_IC, odak=(0.5, 0.45), kel='Tarihî'),
                      Foto(MUDURNU, odak=(0.5, 0.5), zoom=(1.0, 1.12), kel='UNESCO')],
              sayi=Sayi(yazi='1382', etiket='Yıldırım Bayezid Külliyesi', kel='bin üç')),
        Vurus('Ama asıl sürpriz sonda. Dört. Abant Gölü de Yedigöller de heyelanla doğdu: '
              'kayan topraklar vadileri kapattı, sular birikti.',
              baslik='Heyelanın yaptığı göller',
              gorsel=[Foto(ABANT, odak=(0.45, 0.55), zoom=(1.0, 1.1)),
                      Konum('Abant', 40.6067, 31.2797, kel='Abant'),
                      Foto(YEDIGOL1, odak=(0.5, 0.5), zoom=(1.0, 1.12), kel='heyelanla'),
                      Foto(YEDIGOL2, odak=(0.5, 0.45), kel='vadileri')]),
        Vurus('Ve beş. Osmanlı sarayının mutfağında Bolulu aşçılar vardı. Bir araştırmaya göre bu, '
              'sanıldığı gibi Fatih döneminde değil, bin sekiz yüz yirmi altıdan sonra yaygınlaştı. '
              'Bolu’nun Mengen ilçesine bugün aşçılar diyarı deniyor.',
              baslik='Sarayın aşçıları',
              gorsel=[Foto(MUTFAK_DIS, odak=(0.5, 0.35), zoom=(1.0, 1.1)),
                      Foto(KAZAN, odak=(0.5, 0.55), zoom=(1.0, 1.12), kel='Bolulu'),
                      Foto(TENCERE, odak=(0.5, 0.6), kel='Fatih'),
                      Foto(KANCA, odak=(0.33, 0.45), zoom=(1.05, 1.15), kel='bin sekiz'),
                      Konum('Mengen', 40.9378, 32.0756, kel='Mengen')],
              sayi=Sayi(yazi='1826', etiket='sonrası saray mutfağında', kel='bin sekiz')),
        Vurus('Bolulu bir arkadaşına gönder, bakalım biliyor mu? Yarın plaka on beş: Burdur.',
              kapanis=True,
              gorsel=[Foto(KAPANIS, odak=(0.55, 0.45), zoom=(1.0, 1.1))]),
    ],
    aciklama='''Osmanlı sarayının aşçıları nereliydi? 👨‍🍳 Plaka 14: Bolu!

1️⃣ Bolu’nun %65’i ormanla kaplı. Bu oranla Türkiye’de 4. sırada (Orman Genel Müdürlüğü 2025 verisi; ilk sırada %72 ile Karabük var).
2️⃣ Bolu’da yaklaşık 200 göl ve gölet var. Bu yüzden “göller diyarı” diye anılıyor.
3️⃣ Mudurnu’daki Yıldırım Bayezid Külliyesi 1382’den kalma (hamam kitabesine göre). “Tarihî Ahi Kasabası Mudurnu”, 2015’ten beri UNESCO Dünya Mirası Geçici Listesi’nde.
4️⃣ Abant Gölü de Yedigöller de heyelan set gölü: Kayan toprak kütleleri vadileri kapattı, sular arkasında birikti.
5️⃣ Osmanlı saray mutfağında Bolulu aşçılar vardı. Sık duyulan “Fatih döneminden beri” bilgisi tek ve kaynaksız bir rivayete dayanıyor; saray kayıtlarını inceleyen bir araştırmaya göre (Arif Bilgin, 2021) Bolu merkez, Dörtdivan ve Seben’den gelen aşçılar asıl 1826’dan sonra saray mutfaklarında yoğunlaştı. Bugün Mengen “aşçılar diyarı” olarak biliniyor; ilçenin girişinde 15,5 metrelik bir aşçı heykeli var.

Bolulu bir arkadaşına gönder, bakalım biliyor mu? 📤
Yarın: Plaka 15 Burdur. Takip et: @hertelden.60snbilgi''',
    etiketler=['#bolu', '#mengen', '#plakaplakatürkiye', '#türkiye', '#hertelden'],
    ilk_yorum='Bolu’da en sevdiğin yer neresi: Abant mı, Yedigöller mi, Gölcük mü?',
)
