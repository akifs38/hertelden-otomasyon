from belgesel import *
# Not: harita cümlesi noktayla bitince TTS iki kez 45-50 sn'lik bozuk ses üretti; cümle ünlemle bitiriliyor.

# Fotoğraflar: Wikimedia Commons (lisans ve yazar açıklamaya otomatik eklenir)
# Kaynaklar: Gül yağı: TÜRKPATENT "Başarı Hikâyeleri: Isparta Gül Yağı" (Ocak 2023; "Yaklaşık 3-4 ton taze gül çiçeğinden
#   1 kg gül yağı üretilmektedir"; menşe adı, tescil no 421, 07.03.2019; çiçekler sabah 05:00-10:00 arası toplanır);
#   AA 21.05.2026 (ekonomist.com.tr: "Dünya gül yağı üretiminin yüzde 65'inin yapıldığı kentte"; "Güneşin yağ oranını
#   azaltması nedeniyle sabah erken saatlerde"; "Müftüzade Gülcü İsmail Efendi'nin 1888'de Bulgaristan'ın Kızanlık
#   kentinden bastonunun içinde getirdiği" → seste "rivayete göre"); NTV/İHA Haziran 2026 ("yaklaşık yüzde 65'ini
#   karşılayan kentte"; "3 ila 4 ton gül çiçeğinden yalnızca 1 kilogram"). Isparta Belediyesi'nin Gülcü Mahallesi'ndeki
#   Müftüzade İsmail Efendi anıtı (Commons: Isparta Gulcu Mahallesi.jpg) da 1888 ve Kazanlık'ı yazıyor.
#   Eğirdir Gölü: Küre Ansiklopedi "Eğirdir Gölü" ("Türkiye'nin ikinci en büyük tatlı su gölü"); NTV 2025 ("Türkiye'nin
#   ikinci en büyük tatlı su kaynağı"); KTB Eğirdir sayfası ("Eğirdir Lake, which changes its colour at all hours of the
#   day"); Commons açıklaması ("widely known as Seven-colour Lake").
#   Elma: Isparta İl Tarım ve Orman Müdürlüğü "Elma Diyarı Isparta'da Hasat Başladı" ("2022 yılı TÜİK verilerine göre";
#   "Türkiye'de üretilen elmanın yaklaşık % 25'i ... 1 milyon 230 bin 580 ton ile Isparta'da"; Isparta Elması Ağustos
#   2023'te coğrafi işaret aldı).
#   Lavanta: CNN Türk/DHA 14.07.2022 ("lavanta üretimi, Türkiye'de ilk olarak Isparta'nın Keçiborlu ilçesine bağlı
#   Kuyucak köyünde başladı"); Milliyet/DHA 14.07.2020 ve NTV 2018 ("yalnızca 250 kişinin yaşadığı"); NTV/AA 23.09.2019,
#   Isparta Valiliği açıklaması ("Kuyucak köyüne bu yıl lavanta sezonunda yaklaşık 750 bin ziyaretçinin geldiği").
#   Can Adası: KTB Eğirdir sayfası ("Can Island of which deed was submitted to Mustafa Kemal ATATÜRK"); Posta/AA 12.03.2026
#   (Doç. Dr. Mehmet Gürdal: Atatürk 6 Mart 1930'da trenle geldi, "Ne muhteşem bir manzara"; "1933 yılında belediye
#   encümeninin aldığı kararla Eğirdir halkının Atatürk'e bir ada hediye ettiğini").
# Gül yaprağı (YAPRAK) ve elma (ELMA1/2) fotoğrafları temsilîdir, Isparta'da çekilmedi; yer iddiası yok.
YAPRAK = 'File:Rosa × damascena prepared for Jam by Mardetanha.jpg'
GUL = 'File:"Isparta rose" in our garden - panoramio.jpg'
SEHIR = 'File:DaglardanIsparta.jpg'
GOL_HAVA = 'File:Yedi Renkli Göl – Eğirdir.jpg'
GOL_DAG = 'File:Panoramic view of Eğirdir and Lake Eğirdir from Akpınar, March 2024 08.jpg'
GOL_AKSAM = 'File:Lake Eğirdir waterfront in Eğirdir, March 2024 04.jpg'
ADALAR = 'File:Lake Egirdir.jpg'
GOL_GUNEY = 'File:Southern end of Lake Eğirdir from Akpınar, March 2024 03.jpg'
ELMA1 = 'File:Apples.jpg'
ELMA2 = 'File:Apples in basket 2018 G2.jpg'
LAVANTA = 'File:Isparta Kuyucak Köyü Lavanta Bahçeleri.jpg'
IMBIK = 'File:Isparta museum rose oil production 4987.jpg'
DUKKAN = 'File:Isparta Rose products 5023.jpg'
ANIT = 'File:Isparta rose grower monument 2467.jpg'
LAMBA = 'File:Isparta; Rosenlampe bei Sonnenuntergang.jpg'

BOLUM = dict(
    kimlik='il32_isparta',
    zaman='2027-01-04 12:00',
    baslik='32 Isparta: 4 ton çiçekten yalnızca 1 kilo ne çıkar?',
    bicim='belgesel',
    ses='Puck',
    hiz=1.08,
    stil='',
    plaka='32',
    il='Isparta',
    renk='#FF5C93',
    sonraki=('33', 'Mersin'),
    vuruslar=[
        Vurus('Dört ton çiçekten yalnızca bir kilo çıkıyor. Nedir bu? Cevabı videonun sonunda.',
              kanca=['4 TON ÇİÇEK', '*1 KİLO?*'],
              gorsel=[Foto(YAPRAK, odak=(0.5, 0.5), zoom=(1.0, 1.08)),
                      Foto(GUL, odak=(0.55, 0.62), zoom=(1.0, 1.08), kel='Nedir')]),
        Vurus('Plaka otuz iki: Isparta. İşte bilmediğin beş şey!',
              harita=True,
              gorsel=[Foto(SEHIR, odak=(0.5, 0.55), zoom=(1.0, 1.1), kel='İşte')]),
        Vurus('Bir. Eğirdir Gölü, Türkiye’nin ikinci büyük tatlı su gölü. '
              'Rengi gün boyunca saat saat değişiyor.',
              baslik='Renk değiştiren göl',
              gorsel=[Foto(GOL_HAVA, odak=(0.5, 0.5), zoom=(1.0, 1.1)),
                      Foto(GOL_DAG, odak=(0.6, 0.55), zoom=(1.0, 1.1), kel='ikinci'),
                      Foto(GOL_AKSAM, odak=(0.45, 0.5), zoom=(1.0, 1.1), kel='Rengi')],
              sayi=Sayi(yazi='2. BÜYÜK', etiket='tatlı su gölü', kel='ikinci')),
        Vurus('İki. Türkiye’de yetişen her dört elmadan biri Isparta’dan çıkıyor. '
              'Isparta elması coğrafi işaretle tescilli.',
              baslik='Her dört elmadan biri',
              gorsel=[Foto(ELMA1, odak=(0.5, 0.45), zoom=(1.0, 1.1)),
                      Foto(ELMA2, odak=(0.5, 0.5), zoom=(1.0, 1.1), kel='Isparta’dan'),
                      Foto(GOL_GUNEY, odak=(0.5, 0.55), zoom=(1.0, 1.1), kel='coğrafi')],
              sayi=Sayi(25, 'Türkiye elmasının (TÜİK 2022)', kel='dört', onek='%')),
        Vurus('Üç. Türkiye’de lavanta tarımı ilk kez Kuyucak köyünde başladı. '
              'İki yüz elli kişilik köye bir yazda yedi yüz elli bin kişi geldi.',
              baslik='Lavanta köyü',
              gorsel=[Foto(LAVANTA, odak=(0.5, 0.55), zoom=(1.0, 1.1)),
                      Konum('Kuyucak', 37.88, 30.29, kel='Kuyucak'),
                      Foto(LAVANTA, odak=(0.35, 0.78), zoom=(1.2, 1.32), kel='İki')],
              sayi=Sayi(750000, 'ziyaretçi, tek sezonda (2019)', kel='yedi')),
        Vurus('Ama asıl sürpriz sonda. Dört. Eğirdir halkı, bin dokuz yüz otuz üçte göldeki Can Adası’nı '
              'Atatürk’e hediye etti.',
              baslik='Atatürk’e hediye ada',
              gorsel=[Foto(ADALAR, odak=(0.38, 0.4), zoom=(1.0, 1.1)),
                      Konum('Can Adası', 37.880, 30.845, kel='göldeki'),
                      Foto(GOL_HAVA, odak=(0.52, 0.42), zoom=(1.25, 1.4), kel='Atatürk’e')],
              sayi=Sayi(yazi='1933', etiket='ada Atatürk’e hediye edildi', kel='bin')),
        Vurus('Ve beş. Cevap: gül yağı! Bir kilo yağ için üç dört ton gül gerekiyor. '
              'Dünyadaki gül yağının yaklaşık yüzde altmış beşi Isparta’dan çıkıyor. '
              'Rivayete göre ilk gül fidesi, bin sekiz yüz seksen sekizde bir bastonun içinde geldi.',
              baslik='Güller şehri',
              gorsel=[Foto(GUL, odak=(0.5, 0.6), zoom=(1.0, 1.1)),
                      Foto(IMBIK, odak=(0.4, 0.5), zoom=(1.0, 1.1), kel='kilo'),
                      Foto(DUKKAN, odak=(0.5, 0.5), zoom=(1.0, 1.1), kel='Dünyadaki'),
                      Foto(ANIT, odak=(0.45, 0.35), zoom=(1.0, 1.1), kel='Rivayete')],
              sayi=Sayi(65, 'dünya gül yağı üretimi', kel='yüzde', onek='%')),
        Vurus('Ispartalı bir arkadaşına gönder, bakalım biliyor mu? Yarın plaka otuz üç: Mersin.',
              kapanis=True,
              gorsel=[Foto(LAMBA, odak=(0.5, 0.35), zoom=(1.0, 1.1))]),
    ],
    aciklama='''4 ton çiçekten yalnızca 1 kilo çıkan şey ne? 🌹 Plaka 32: Isparta!

1️⃣ Eğirdir Gölü, Türkiye’nin ikinci büyük tatlı su gölü. Rengi gün içinde değiştiği için “yedi renkli göl” diye de anılıyor.
2️⃣ Türkiye’de üretilen elmanın yaklaşık %25’i Isparta’dan çıkıyor (TÜİK 2022: 1,23 milyon ton). Isparta Elması 2023’te coğrafi işaretle tescillendi. 🍎
3️⃣ Türkiye’de lavanta üretimi ilk kez Keçiborlu’nun Kuyucak köyünde başladı. Yaklaşık 250 kişinin yaşadığı köye 2019’daki lavanta sezonunda yaklaşık 750 bin ziyaretçi geldi (Isparta Valiliği). 💜
4️⃣ Atatürk 1930’da trenle geçerken Eğirdir manzarasına hayran kaldı. 1933’te Eğirdir halkı, belediye encümeni kararıyla göldeki Can Adası’nı ona hediye etti.
5️⃣ Cevap: gül yağı! 1 kg gül yağı için 3–4 ton taze gül gerekiyor. Güneş yağ oranını düşürdüğü için çiçekler sabahın erken saatlerinde toplanıyor. Dünya gül yağı üretiminin yaklaşık %65’i Isparta’da yapılıyor (AA). Rivayete göre ilk gül, 1888’de Müftüzade İsmail Efendi’nin bastonunun içinde Bulgaristan’ın Kazanlık kentinden getirildi. Isparta Gül Yağı 2019’dan beri coğrafi işaretli. 🌹

Ispartalı bir arkadaşına gönder 📤
Yarın: Plaka 33 Mersin. Takip et: @hertelden.60snbilgi''',
    etiketler=['#isparta', '#gül', '#plakaplakatürkiye', '#türkiye', '#hertelden'],
    ilk_yorum='Isparta denince aklına ilk ne geliyor? Gül mü, elma mı, lavanta mı?',
)
