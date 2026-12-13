from belgesel import *

# Fotoğraflar: Wikimedia Commons (lisans ve yazar açıklamaya otomatik eklenir)
KANCA = 'File:Nemrut Krater Gölü ve Milli Parkı.jpg'
SEHIR = 'File:Bitlis Kalesi view to hill 1364.jpg'
SUPHAN1 = 'File:Süphan Dağı Süphan Mountain.jpg'
SUPHAN2 = 'File:Suphan 01.jpg'
SUPHAN_HAVA = "File:Süphan Dağı vu d'avion.jpg"
AHLAT1 = 'File:Ahlat 24 05 2010 Meydanklık Mezarlığı Grabsteine auf seldschukischem Friedhof.jpg'
AHLAT2 = 'File:Turkey Seljuk Cemetery Ahlat (10).jpg'
AHLAT3 = 'File:Turkey Seljuk Cemetery Ahlat (06).jpg'
KAR1 = 'File:Bêdlis.jpg'
KAR2 = 'File:Bitlis nemrut gölü.jpg'
KAR3 = 'File:Bitlis tatvan.jpg'
TREN = 'File:07.10.26 Tatvan DE22071.jpg'
FERIBOT1 = 'File:Fähre Vansee.jpg'
FERIBOT2 = 'File:Train ferry Van 4.JPG'
FERIBOT3 = 'File:Train ferry Van 1.JPG'
NEMRUT_HAVA = 'File:Nemrut Krater Gölü havadan hdr.jpg'
NEMRUT1 = 'File:Nemrut Krater Gölü 01.jpg'
ILIGOL = 'File:Nemrut Kalderası Ilıgöl.jpg'
KAPANIS = 'File:Nemrut Krater Gölü 02.jpg'

BOLUM = dict(
    kimlik='il13_bitlis',
    zaman='2026-12-16 18:00',
    baslik='13 Bitlis: Yanardağın içinde iki göl',
    bicim='belgesel',
    ses='Puck',
    hiz=1.08,
    stil='',
    plaka='13',
    il='Bitlis',
    renk='#FF7A45',
    sonraki=('14', 'Bolu'),
    vuruslar=[
        Vurus('Bir yanardağın içinde iki göl var: biri soğuk, biri sıcak. Nasıl mı? Cevabı videonun sonunda.',
              kanca=['YANARDAĞIN İÇİNDE', '*İKİ GÖL!*'],
              gorsel=[Foto(KANCA, odak=(0.3, 0.45), zoom=(1.0, 1.1))]),
        Vurus('Plaka on üç: Bitlis. İşte bilmediğin beş şey.',
              harita=True,
              gorsel=[Foto(SEHIR, odak=(0.35, 0.45), zoom=(1.0, 1.1), kel='İşte')]),
        Vurus('Bir. Dört bin elli sekiz metrelik Süphan Dağı, Türkiye’nin üçüncü en yüksek dağı. '
              'Üstelik o da sönmüş bir yanardağ.',
              baslik='Türkiye’nin 3. zirvesi',
              gorsel=[Foto(SUPHAN1, odak=(0.55, 0.5), zoom=(1.0, 1.12)),
                      Foto(SUPHAN2, odak=(0.5, 0.45), kel='Süphan'),
                      Foto(SUPHAN_HAVA, odak=(0.5, 0.45), zoom=(1.0, 1.15), kel='üçüncü')],
              sayi=Sayi(4058, 'metre: Türkiye’nin 3. dağı', kel='Dört', sonek=' m')),
        Vurus('İki. Ahlat’taki Selçuklu mezarlığında sekiz binden fazla mezar taşı var. '
              'Onlara Anadolu’nun Orhun Abideleri deniyor.',
              baslik='Anadolu’nun Orhun Abideleri',
              gorsel=[Konum('Ahlat', 38.7531, 42.4950),
                      Foto(AHLAT1, odak=(0.45, 0.5), zoom=(1.0, 1.12), kel='mezarlığında'),
                      Foto(AHLAT2, odak=(0.45, 0.45), kel='fazla'),
                      Foto(AHLAT3, odak=(0.55, 0.45), zoom=(1.0, 1.12), kel='Orhun')],
              sayi=Sayi(8000, 'Selçuklu mezar taşı', kel='sekiz', sonek='+')),
        Vurus('Üç. Bitlis kışın kara gömülüyor. Meteoroloji burada iki yüz elli santimetre kar kalınlığı ölçtü.',
              baslik='Kara gömülen şehir',
              gorsel=[Foto(KAR1, odak=(0.5, 0.6), zoom=(1.0, 1.12)),
                      Foto(KAR2, odak=(0.45, 0.5), kel='Meteoroloji'),
                      Foto(KAR3, odak=(0.5, 0.45), zoom=(1.0, 1.12), kel='santimetre')],
              sayi=Sayi(250, 'kar kalınlığı ölçüldü', kel='iki yüz', sonek=' cm')),
        Vurus('Ama asıl sürpriz sonda. Dört. Tatvan’da tren vagonları gemiye biniyor. '
              'En büyük feribot, elli vagonu Van Gölü’nün karşı kıyısına taşıyabiliyor.',
              baslik='Gemiye binen tren',
              gorsel=[Foto(TREN, odak=(0.3, 0.55), zoom=(1.0, 1.1)),
                      Foto(FERIBOT1, odak=(0.5, 0.45), zoom=(1.0, 1.12), kel='tren'),
                      Foto(FERIBOT2, odak=(0.3, 0.45), kel='En büyük'),
                      Foto(FERIBOT3, odak=(0.5, 0.55), zoom=(1.0, 1.12), kel='Van Gölü’nün')],
              sayi=Sayi(50, 'vagon tek seferde', kel='elli')),
        Vurus('Ve beş. Nemrut yanardağının kraterinde iki göl var. Büyüğü Türkiye’nin en büyük krater gölü; '
              'suyu tatlı ve soğuk. Küçüğünü ise kırk dereceyi aşan sıcak kaynaklar ısıtıyor.',
              baslik='Volkanda iki göl',
              gorsel=[Konum('Nemrut', 38.6500, 42.2300),
                      Foto(NEMRUT_HAVA, odak=(0.45, 0.55), zoom=(1.0, 1.12), kel='kraterinde'),
                      Foto(NEMRUT1, odak=(0.5, 0.5), kel='Büyüğü'),
                      Foto(ILIGOL, odak=(0.5, 0.5), zoom=(1.0, 1.15), kel='Küçüğünü')],
              sayi=Sayi(40, 'dereceyi aşan sıcak kaynaklar', kel='kırk', sonek='°C+')),
        Vurus('Bitlisli bir arkadaşına gönder, bakalım biliyor mu? Yarın plaka on dört: Bolu.',
              kapanis=True,
              gorsel=[Foto(KAPANIS, odak=(0.5, 0.5), zoom=(1.0, 1.1))]),
    ],
    aciklama='''Bir yanardağın içinde iki göl var: biri soğuk, biri sıcak! 🌋 Plaka 13: Bitlis!

1️⃣ 4.058 metrelik Süphan Dağı, Türkiye’nin en yüksek 3. dağı. Kendisi de sönmüş bir yanardağ.
2️⃣ Ahlat’taki Selçuklu Meydan Mezarlığı’nda 8.000’den fazla mezar taşı var; bazıları 3,5 metreyi buluyor. Üzerlerindeki yazı ve süslemeler yüzünden “Anadolu’nun Orhun Abideleri” diye anılıyor, UNESCO Dünya Mirası Geçici Listesi’nde.
3️⃣ Bitlis kışın kara gömülüyor: Meteoroloji Genel Müdürlüğünün Bitlis istasyonunda ölçtüğü en yüksek kar kalınlığı 250 cm (5 Mart 2012).
4️⃣ Tatvan’da yük vagonları feribotlara yüklenip Van Gölü’nün karşı kıyısına taşınıyor. Türkiye’nin en büyük feribotu tek seferde 50 vagon alabiliyor.
5️⃣ Nemrut Kalderası’nda iki göl var: Nemrut Gölü, Türkiye’nin en büyük krater gölü (176 m derinlik, tatlı ve soğuk su). Hemen yanındaki küçük Ilıgöl’ü ise sıcaklığı 40°C’yi aşan kaynaklar besliyor. (Sık duyulan “dünyanın en büyük ikinci krater gölü” iddiası için güvenilir bir kaynak bulamadık.)

Bitlisli bir arkadaşına gönder, bakalım biliyor mu? 📤
Yarın: Plaka 14 Bolu. Takip et: @hertelden.60snbilgi''',
    etiketler=['#bitlis', '#nemrutkratergölü', '#plakaplakatürkiye', '#türkiye', '#hertelden'],
    ilk_yorum='Nemrut Krater Gölü’ne giden var mı? Bitlis’te en sevdiğin yer neresi?',
)
