from belgesel import *

# Fotoğraflar: Wikimedia Commons (lisans ve yazar açıklamaya otomatik eklenir)
# Kaynaklar: Hristiyan adı: Elçilerin İşleri 11:26 ("Öğrencilere ilk kez Antakya'da 'Mesihçi' adı verildi"); Wikipedia
#   "Antioch" ("The Christian New Testament asserts that the name 'Christian' first emerged in Antioch"; "the cradle of
#   Christianity"); Küre Ansiklopedi "St. Pierre Kilisesi" ("Hristiyanlığın ilk kiliselerinden biri olarak kabul edilen";
#   "Tarihte 'Hristiyan' adı ilk kez burada bu cemaat için kullanılmıştır"; anıt müze, hac yeri).
#   Asi Nehri: Wikipedia "Orontes River" ("begins in Lebanon, flowing northwards through Syria before entering the
#   Mediterranean Sea near Samandağ"); 1911 Britannica "Orontes" ("runs due north"; ʻĀsī "rebel", Araplarca coşkun akışı,
#   verimsiz yatağı ya da Mekke'den uzağa akması diye yorumlanır → seste "rivayete göre"); Küre "Asi Nehri" (güneyden
#   kuzeye aktığı için "Asi" adını almıştır).
#   UNESCO: BirGün 03.11.2017 "UNESCO, Hatay mutfağını 'Yaratıcı Şehirler Ağı'na layık gördü" (Antep'ten sonra).
#   Künefe: TÜRKPATENT 14.03.2023 ("Antakya Künefesi ... was registered in the European Union on March 13, 2023";
#   "our 9th registered geographical indication in the European Union").
#   Titus Tüneli: KTB turkishmuseums.com "Hatay Çevlik Archaeological Site" ("1380 m long, 7 m high, and 6 m wide";
#   "started during the reign of Roman Emperor Vespasianus"; "completed during the reign of his son Imp Titus";
#   "divert flood waters ... protect the city harbor from alluvial deposits"); NTV/AA 07.09.2021 (1380 m, 7 m, 6 m);
#   Wikipedia "Vespasianus Titus Tunnel" (Seleucia Pieria limanı; "using manpower only"; 36.1206 K, 35.9219 D).
#   Üçüncü şehir: Josephus, Yahudi Savaşı 3.29 (Antakya "Roma egemenliğindeki dünyanın üçüncü şehri"); Wikipedia
#   "Antioch" ("the third largest in the Roman Empire after Rome and Alexandria").
STP_KANCA = 'File:Antakya Church of St. Peter exterior ın 2019 04.jpg'
STP_YAKIN = 'File:Antakya Church of St. Peter exterior ın 2025 05.jpg'
STP_IC = 'File:Hatay Antakya St. Pierre Kilisesi 05.jpg'
STP_CEPHE = 'File:Antakya Church of St. Peter exterior ın 2019 02.jpg'
STP_GUL = 'File:Antakya Church of St. Peter exterior ın 2019 03.jpg'
SEHIR = 'File:Antakya - panoramio (1).jpg'
ASI_GUN = 'File:Hatay Antakya Turkey 2013 River.jpg'
ASI_KENT = 'File:Asi Nehri, Antakya - panoramio (1).jpg'
ASI_DOGA = 'File:Aknehir\'den Asi Nehri - panoramio.jpg'
KADAYIF = 'File:Antakya Tel kadayıf preparation in 1996 40.jpg'
KUNEFE_TEPSI = 'File:Antakya kunefesi.jpg'
KUNEFE_FISTIK = 'File:Künefe 20230904.jpg'
KUNEFE_DILIM = 'File:Künefe from Antakya in Ankara.jpg'
TITUS_GIRIS = 'File:Vespasianus Titus Tunnel, an ancient water tunnel built in the 1st century AD during the reign of the Roman emperor Vespasianus within the boundaries of Seleucia Pieria (Samandag), Turkey (35932733620).jpg'
TITUS_ISIK = 'File:Samandag4.JPG'
ESKI_KENT = 'File:Antakya Decorated buildings in 2019 34.jpg'
MOZ_DIONYSOS = 'File:Antakya Archaeology Museum Dionysus mosaic sept 2019 5909.jpg'
MOZ_IFIGENYA = 'File:Antakya Archaeological Museum Antakya Iphigenia in Aulis mosaic in 2019 09.jpg'
MOZ_SALON = 'File:Hatay Archeology Museum (02).jpg'
KAPANIS = 'File:Asi Nehri, Antakya - panoramio.jpg'

BOLUM = dict(
    kimlik='il31_hatay',
    zaman='2027-01-03 12:00',
    baslik='31 Hatay: “Hristiyan” adı ilk kez nerede kullanıldı?',
    bicim='belgesel',
    ses='Puck',
    hiz=1.08,
    stil='',
    plaka='31',
    il='Hatay',
    renk='#FFC145',
    sonraki=('32', 'Isparta'),
    vuruslar=[
        Vurus('Hristiyan adı ilk kez hangi şehirde kullanıldı? Cevabı videonun sonunda.',
              kanca=['HRİSTİYAN ADI', '*İLK NEREDE?*'], kanca_y=640,
              gorsel=[Foto(STP_KANCA, odak=(0.5, 0.6), zoom=(1.0, 1.08)),
                      Foto(STP_YAKIN, odak=(0.5, 0.6), zoom=(1.0, 1.08), kel='Cevabı')]),
        Vurus('Plaka otuz bir: Hatay. İşte bilmediğin beş şey.',
              harita=True,
              gorsel=[Foto(SEHIR, odak=(0.35, 0.5), zoom=(1.0, 1.1), kel='İşte')]),
        Vurus('Bir. Asi Nehri, Lübnan’da doğup güneyden kuzeye akıyor. '
              'Rivayete göre adını bu ters yönden alıyor.',
              baslik='Kuzeye akan nehir',
              gorsel=[Foto(ASI_GUN, odak=(0.5, 0.55), zoom=(1.0, 1.1)),
                      Foto(ASI_DOGA, odak=(0.4, 0.6), zoom=(1.0, 1.1), kel='güneyden'),
                      Foto(ASI_KENT, odak=(0.55, 0.6), zoom=(1.0, 1.1), kel='Rivayete')],
              sayi=Sayi(yazi='KUZEYE', etiket='Lübnan’dan Hatay’a akıyor', kel='güneyden')),
        Vurus('İki. Hatay, UNESCO’nun gastronomi şehirlerinden biri. '
              'Antakya künefesi de Avrupa Birliği’nde tescilli.',
              baslik='Lezzet şehri',
              gorsel=[Foto(KADAYIF, odak=(0.45, 0.45), zoom=(1.0, 1.1)),
                      Foto(KUNEFE_TEPSI, odak=(0.55, 0.5), zoom=(1.05, 1.15), kel='şehirlerinden'),
                      Foto(KUNEFE_FISTIK, odak=(0.5, 0.5), zoom=(1.0, 1.1), kel='künefesi')],
              sayi=Sayi(yazi='2017', etiket='UNESCO gastronomi şehri', kel='UNESCO’nun')),
        Vurus('Üç. Romalılar, sel suları limanı doldurmasın diye dağı oydu: '
              'bin üç yüz seksen metrelik Titus Tüneli.',
              baslik='Dağı oyan Romalılar',
              gorsel=[Foto(TITUS_GIRIS, odak=(0.5, 0.5), zoom=(1.0, 1.1)),
                      Konum('Titus Tüneli', 36.1206, 35.9219, kel='limanı'),
                      Foto(TITUS_ISIK, odak=(0.5, 0.45), zoom=(1.0, 1.1), kel='bin')],
              sayi=Sayi(1380, 'metre, insan gücüyle oyuldu', kel='bin', sonek=' m')),
        Vurus('Ama asıl sürpriz sonda. Dört. Tarihçi Josephus’a göre Antakya, Roma dünyasının üçüncü büyük şehriydi. '
              'O ihtişam bugün dev mozaiklerde yaşıyor.',
              baslik='Roma’nın üçüncü şehri',
              gorsel=[Foto(ESKI_KENT, odak=(0.5, 0.5), zoom=(1.0, 1.1)),
                      Foto(MOZ_DIONYSOS, odak=(0.4, 0.45), zoom=(1.0, 1.1), kel='Josephus’a'),
                      Foto(MOZ_IFIGENYA, odak=(0.5, 0.45), zoom=(1.0, 1.1), kel='üçüncü'),
                      Foto(MOZ_SALON, odak=(0.5, 0.5), zoom=(1.0, 1.1), kel='ihtişam')],
              sayi=Sayi(yazi='3. ŞEHİR', etiket='Roma ve İskenderiye’den sonra', kel='üçüncü')),
        Vurus('Ve beş. İncil’e göre İsa’nın takipçilerine ilk kez Antakya’da Hristiyan dendi. '
              'Buradaki Saint Pierre Kilisesi, en eski kiliselerden biri sayılıyor!',
              baslik='Hristiyan adının doğduğu yer',
              gorsel=[Foto(STP_IC, odak=(0.5, 0.4), zoom=(1.0, 1.08)),
                      Konum('Saint Pierre Kilisesi', 36.2106, 36.1744, kel='ilk'),
                      Foto(STP_CEPHE, odak=(0.5, 0.55), zoom=(1.0, 1.1), kel='Buradaki'),
                      Foto(STP_GUL, odak=(0.5, 0.45), zoom=(1.0, 1.1), kel='en')],
              sayi=Sayi(yazi='İLK KEZ', etiket='“Hristiyan” adı Antakya’da', kel='Hristiyan')),
        Vurus('Hataylı bir arkadaşına gönder, bakalım biliyor mu? Yarın plaka otuz iki: Isparta.',
              kapanis=True,
              gorsel=[Foto(KAPANIS, odak=(0.45, 0.5), zoom=(1.0, 1.1))]),
    ],
    aciklama='''“Hristiyan” adı ilk kez hangi şehirde kullanıldı? 🤔 Plaka 31: Hatay!

1️⃣ Asi Nehri (antik adıyla Orontes) Lübnan’da doğuyor, Suriye’den geçerek güneyden kuzeye akıyor ve Hatay’a girip Samandağ’da denize dökülüyor. Rivayete göre “asi” adını bu ters yönden alıyor; Arapça “âsî” (isyankâr) adının coşkun akışından geldiği de anlatılır.
2️⃣ Hatay, 2017’den beri UNESCO Yaratıcı Şehirler Ağı’nda gastronomi şehri. Antakya Künefesi de 13 Mart 2023’te Avrupa Birliği’nde coğrafi işaretle tescillendi; Türkiye’nin AB’deki 9. tescilli ürünü oldu.
3️⃣ Samandağ Çevlik’teki Vespasianus–Titus Tüneli, sel sularının antik Seleukeia Pieria limanını doldurmaması için Roma döneminde kayaya oyuldu. 1.380 m uzunluğunda, 7 m yüksekliğinde ve 6 m genişliğinde; yapımına İmparator Vespasianus döneminde başlandı.
4️⃣ Tarihçi Josephus’a (MS 1. yüzyıl) göre Antakya, Roma ve İskenderiye’den sonra Roma dünyasının 3. büyük şehriydi. O dönemin zenginliği bugün Hatay Arkeoloji Müzesi’nin dünyaca ünlü mozaiklerinde görülüyor.
5️⃣ İncil’e (Elçilerin İşleri 11:26) göre İsa’nın takipçilerine ilk kez Antakya’da “Hristiyan” dendi. Şehrin hemen dışında kayaya oyulmuş Saint Pierre Kilisesi, Hristiyanlığın en eski kiliselerinden biri kabul ediliyor ve bugün önemli bir hac yeri. ⛪

Hataylı bir arkadaşına gönder 📤
Yarın: Plaka 32 Isparta. Takip et: @hertelden.60snbilgi''',
    etiketler=['#hatay', '#antakya', '#plakaplakatürkiye', '#türkiye', '#hertelden'],
    ilk_yorum='Hatay’da ilk neyin tadına bakardın? Künefe mi, tepsi kebabı mı?',
)
