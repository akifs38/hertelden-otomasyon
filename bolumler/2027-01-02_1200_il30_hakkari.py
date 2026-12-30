from belgesel import *

# Fotoğraflar: Wikimedia Commons (lisans ve yazar açıklamaya otomatik eklenir)
# Kaynaklar: Hakkari stelleri: V. Sevin & A. Özfırat, "Hakkari Stelleri: Doğu Anadolu'da Savaşçı Çobanlar İlk Not",
#   Belleten 65/243 (2001): "1998 yılı temmuzunda kent merkezindeki Hakkari Kalesi'nin kuzey eteklerinde 13 adet
#   dikilitaşın varlığı saptandı"; "Yükseklikleri 0.70 m. ile 3.10 m. arasında"; 11'i erkek, 2'si büyük olasılıkla kadın;
#   "M.Ö. II. binyılın ortaları ile sonları arasına" tarihlenebilir; "Avrasya bozkır kültürünün bir parçası"; beyler
#   ve güçlü kadınlar (tanrı değil). V. Sevin, "Mystery Stelae", Archaeology 53/4 (2000): bir kişi 1998 yazında çatı
#   onarımı için toprak kazarken buldu; "13 stelae of a type never seen before in Anatolia or the Near East";
#   "by the early first millennium B.C." Seste tarih "üç bin yıl kadar önce" (iki tarihlemeyi de kapsar).
#   Ters lale: KTB goturkiye.com/hakkari/smell (Hakkari'de merkez, Şemdinli, Yüksekova'da yetişir); NTV/DHA 21.05.2019
#   ("Anavatanı Hakkari olan ters lale", Ceylanlı, 2.500 m); Küre Ansiklopedi (yere sarktığı için "ağlayan gelin");
#   CNN Türk 21.04.2020 (koparmanın Çevre Kanunu'na göre cezası).
#   Zap Suyu: KTB goturkiye.com/hakkari/see ("one of the fastest rivers of Türkiye"); Küre Ansiklopedi "Zap Suyu
#   Vadisi" (Musul'un güneyinde Dicle'ye karışır; rafting).
#   Cennet Cehennem Vadisi: Hürriyet Daily News 27.06.2026 ("One side of the valley is covered with snow masses and
#   glaciers ... while the other is filled with blooming flowers"); AA/Haber7 27.06.2020 (haziranda kar ve buz).
#   Reşko/Uludoruk: Wikipedia "Mount Cilo" (4.135 m, Ağrı'dan sonra ikinci); AA/Haber7 14.12.2020 ("Türkiye'nin en
#   büyük vadi buzulu: Uludoruk Buzulları"); Wikipedia "Hakkari Cilo-Sat Mountains National Park" (26.09.2020).
STEL_KANCA = 'File:Stele hakkari, 1500 ac ca., figura di guerriero con copricapo tipo keffiyah, cinturone, pugnale, lancia, lingotti, coltello a serramanico 01.jpg'
STEL_BAHCE = 'File:Van Museum from Hakkâri 3961.jpg'
STEL_SAPKA = 'File:Stele hakkari, 1500 ac ca., figura di guerriero con cappello, cinturone, pugnale, lancia, bastone, ascia, bastone ricurvo, lingotto, bambino e anumali 01.jpg'
STEL_CADIR = 'File:Stele hakkari, 1500 ac ca., figura di guerriero con copricapo, cinturone, pugnale, lancia, accetta, lingotto, tenda, figurette umane e capra di montagna.jpg'
STEL_HANCER = 'File:Stele hakkari, 1500 ac ca., figura di guerriero con copricapo tipo keffiyah, cinturone, pugnale, lancia, lingotti, coltello a serramanico 02 perizoma.jpg'
LALE_DIKEY = 'File:Corona imperial (Fritillaria imperialis), Jardín Botánico, Múnich, Alemania 2012-04-21, DD 01.JPG'
LALE_KAYA = 'File:.Fritillaria imperialis.jpg'
LALE_TEK = 'File:Fritillaria imperialis-0418.jpg'
ZAP = 'File:Zap Nehri.jpg'
ZAP_VADI = 'File:Yüksekova 11.JPG'
ZAB_IRAK = 'File:Greater Zab River near Erbil Iraqi Kurdistan.jpg'
CC_YOL = 'File:Cennet Cehennem Vadisi - Hakkari ili.jpg'
CC_KAR = 'File:Cennet Cehennem Vadisi - Hakkari Dağları.jpg'
CC_CICEK = 'File:Cennet Cehennem Vadisi.jpg'
CILO_SAT = 'File:Hakkâri Cilo and Sat Mountains jully 2023.jpg'
CILO_DAGI = 'File:Hakkari Cilo Dağı.jpg'
BUZUL = 'File:View of the valley from Cilo glacier , July 2023.jpg'
SEHIR = 'File:Mountain Hyacinth - panoramio.jpg'
KAPANIS = 'File:Cennet Cehennem Vadisi - Hakkari.jpg'

BOLUM = dict(
    kimlik='il30_hakkari',
    zaman='2027-01-02 12:00',
    baslik='30 Hakkari: Toprağı kazdı, taş savaşçılar çıktı',
    bicim='belgesel',
    ses='Puck',
    hiz=1.08,
    stil='',
    plaka='30',
    il='Hakkari',
    renk='#FB923C',
    sonraki=('31', 'Hatay'),
    vuruslar=[
        Vurus('Hakkari’de bir adam toprak kazarken, karşısına taştan savaşçılar çıktı. Kimdi bunlar? Cevabı videonun sonunda.',
              kanca=['TOPRAK KAZDI,', '*TAŞ SAVAŞÇILAR ÇIKTI!*'],
              gorsel=[Foto(STEL_KANCA, odak=(0.5, 0.4), zoom=(1.0, 1.08)),
                      Foto(STEL_BAHCE, odak=(0.45, 0.45), zoom=(1.0, 1.1), kel='Kimdi')]),
        Vurus('Plaka otuz: Hakkari. İşte bilmediğin beş şey.',
              harita=True,
              gorsel=[Foto(SEHIR, odak=(0.5, 0.55), zoom=(1.0, 1.1), kel='İşte')]),
        Vurus('Bir. Hakkari, ters lalenin anavatanlarından biri. '
              'Çiçekleri yere baktığı için halk ona ağlayan gelin diyor.',
              baslik='Ağlayan gelin',
              gorsel=[Foto(LALE_DIKEY, odak=(0.5, 0.6), zoom=(1.0, 1.1)),
                      Foto(LALE_KAYA, odak=(0.45, 0.4), zoom=(1.0, 1.1), kel='Çiçekleri'),
                      Foto(LALE_TEK, odak=(0.5, 0.35), zoom=(1.05, 1.15), kel='ağlayan')],
              sayi=Sayi(2500, 'metre rakımda bile açıyor', kel='anavatanlarından', sonek=' m')),
        Vurus('İki. Zap Suyu, Türkiye’nin en hızlı akan nehirlerinden biri. '
              'Irak’a geçip Dicle’ye karışıyor.',
              baslik='Hızlı akan Zap',
              gorsel=[Foto(ZAP, odak=(0.45, 0.6), zoom=(1.0, 1.1)),
                      Foto(ZAP_VADI, odak=(0.6, 0.6), zoom=(1.0, 1.1), kel='hızlı'),
                      Foto(ZAB_IRAK, odak=(0.35, 0.65), zoom=(1.0, 1.1), kel='Irak’a')]),
        Vurus('Üç. Cilo’daki Cennet Cehennem Vadisi’nde haziranda bile bir yamaç karla kaplı, '
              'öbür yamaçta çiçekler açıyor.',
              baslik='Kış ile bahar bir arada',
              gorsel=[Foto(CC_YOL, odak=(0.5, 0.45), zoom=(1.0, 1.1)),
                      Foto(CC_KAR, odak=(0.5, 0.35), zoom=(1.0, 1.1), kel='haziranda'),
                      Foto(CC_CICEK, odak=(0.35, 0.65), zoom=(1.0, 1.1), kel='öbür')],
              sayi=Sayi(yazi='HAZİRAN', etiket='kar ile çiçek aynı vadide', kel='haziranda')),
        Vurus('Ama asıl sürpriz sonda. Dört. Reşko zirvesi dört bin yüz otuz beş metre: '
              'Türkiye’nin ikinci en yüksek zirvesi. Eteğinde en büyük vadi buzulumuz var!',
              baslik='Buzullu zirve',
              gorsel=[Foto(CILO_SAT, odak=(0.5, 0.45), zoom=(1.0, 1.1)),
                      Konum('Reşko Zirvesi', 37.4857, 44.0042, kel='Reşko'),
                      Foto(CILO_DAGI, odak=(0.5, 0.35), zoom=(1.0, 1.1), kel='Türkiye’nin'),
                      Foto(BUZUL, odak=(0.45, 0.6), zoom=(1.0, 1.1), kel='Eteğinde')],
              sayi=Sayi(4135, 'metre: Türkiye’nin 2. en yüksek zirvesi', kel='dört bin', sonek=' m')),
        Vurus('Ve beş. O taşlar, Hakkari Kalesi’nin eteğindeki on üç steldi. '
              'Uzmanlara göre üç bin yıl önceki savaşçı çoban beylerini gösteriyorlar. '
              'Anadolu’da benzeri hiç görülmemişti!',
              baslik='Taştan savaşçılar',
              gorsel=[Konum('Hakkari Kalesi', 37.5745, 43.7405),
                      Foto(STEL_CADIR, odak=(0.5, 0.35), zoom=(1.0, 1.08), kel='on'),
                      Foto(STEL_SAPKA, odak=(0.5, 0.35), zoom=(1.0, 1.08), kel='savaşçı'),
                      Foto(STEL_HANCER, odak=(0.5, 0.5), zoom=(1.0, 1.1), kel='Anadolu’da')],
              sayi=Sayi(yazi='3.000 YIL', etiket='Anadolu’da benzeri görülmemişti', kel='Uzmanlara')),
        Vurus('Hakkarili bir arkadaşına gönder, bakalım biliyor mu? Yarın plaka otuz bir: Hatay.',
              kapanis=True,
              gorsel=[Foto(KAPANIS, odak=(0.5, 0.5), zoom=(1.0, 1.1))]),
    ],
    aciklama='''Hakkari’de bir adam toprak kazarken karşısına taştan savaşçılar çıktı. Kimdi bunlar? 🤔 Plaka 30: Hakkari!

1️⃣ Hakkari, ters lalenin anavatanlarından biri. Çiçekleri yere doğru sarktığı için halk ona “ağlayan gelin” diyor. Hakkari dağlarında 2.500 m rakımda bile açıyor; izinsiz koparmanın ve soğanını sökmenin cezası var.
2️⃣ Zap Suyu, Türkiye’nin en hızlı akan nehirlerinden biri. Hakkari’den Irak’a geçiyor ve Musul’un güneyinde Dicle’ye karışıyor. Coşkulu suları rafting için de kullanılıyor.
3️⃣ Cilo Dağları’ndaki Cennet Cehennem Vadisi’nde haziranda bile bir yamaç kar ve buzla kaplıyken öbür yamaçta çiçekler açıyor. Kış ile bahar aynı vadide!
4️⃣ Cilo’daki Reşko (Uludoruk) zirvesi 4.135 m ile Ağrı Dağı’ndan sonra Türkiye’nin en yüksek ikinci zirvesi. Eteğindeki Uludoruk Buzulu, Türkiye’nin en büyük vadi buzulu olarak biliniyor. Cilo ve Sat Dağları 2020’de milli park ilan edildi.
5️⃣ 1998’de Hakkari Kalesi’nin kuzey eteğinde toprak kazan biri ilk taşları buldu, kazıda boyları 0,7 ile 3,1 m arasında değişen 13 stel ortaya çıktı. 11’inde silahlı erkek, 2’sinde büyük olasılıkla kadın figürü var. Uzmanlar onları MÖ 2. binyılın sonları ile 1. binyılın başları arasına tarihliyor ve “savaşçı çoban” beylerini gösterdiğini düşünüyor. Anadolu’da benzeri daha önce görülmemişti; en yakın benzerleri Avrasya bozkırlarında! 🗿

Hakkarili bir arkadaşına gönder 📤
Yarın: Plaka 31 Hatay. Takip et: @hertelden.60snbilgi''',
    etiketler=['#hakkari', '#cilo', '#plakaplakatürkiye', '#türkiye', '#hertelden'],
    ilk_yorum='Hakkari’de en çok görmek istediğin yer neresi? Cilo mu, Zap Vadisi mi?',
)
