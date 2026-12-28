from belgesel import *

# Fotoğraflar: Wikimedia Commons (lisans ve yazar açıklamaya otomatik eklenir)
# Kaynaklar: Kiraz: TDV İslâm Ansiklopedisi "Giresun" ("Eski adı Kerasus olup bugünkü adı da bu kelimeye dayanır";
#   "Kerasus’un civarda bol miktarda yetişen kirazdan geldiği rivayet edilir"; Ammianus Marcellinus'a göre Lucullus
#   kiraz fidanlarını Roma'ya götürdü, ama kiraz Roma'da daha önce de biliniyordu → seste "rivayete göre").
#   Wikipedia "Giresun" (Yunanca κερασός "kiraz"; Pliny, Nat. Hist. 15.30: MÖ 74'e kadar İtalya'da kiraz ağacı yoktu,
#   Lucullus Pontus'tan getirdi). cherry / cerise / kiraz hepsi Yunanca kerasos kökünden.
#   Fındık: Gazete Vatan 13.5.2025 (INC verisi, 2021/22 sezonu: "ülkemizin küresel üretimdeki payı %68 olmuştur");
#   EUR-Lex, Uygulama Tüzüğü (AB) 2022/939, 13.6.2022 ("The name ‘Giresun Tombul Fındığı’ (PDO) is hereby entered
#   in the register"); Gazete Vatan 16.2.2022 (Fiskobirlik, Türkiye'de 2001'de coğrafi işaret).
#   Şebinkarahisar: TDV İA "Şebinkarahisar" (kureansiklopedi.com/tr/detay/sebinkarahisar-3: "Cumhuriyet’in ilk
#   yıllarında müstakil vilâyet merkezi konumunu koruyan şehir 1933’te vilâyet merkezi statüsünden çıkarıldı ve Giresun
#   vilâyetine bağlı bir kaza merkezi haline getirildi"; "şap madeni dolayısıyla ... Şapkarahisar veya Şarkîkarahisar
#   adları kullanılmıştır"); Wikipedia "Şebinkarahisar District" (1933, 2197 sayılı kanun). Koordinat: Wikipedia.
#   Giresun Adası: KTB Giresun İl Kültür ve Turizm Müdürlüğü ("Doğu Karadeniz'in insan yaşayabilen tek adasıdır";
#   "Yüzölçümü 40 dönümü bulan"; "Her yıl 20 Mayıs'ta yapılan Aksu Şenlikleri sırasında dilek tutulur, kayıklarla ada
#   çevresi dolaşılır"; "Altın Post Seferi'nde Herkül ve arkadaşlarının uğradığı yerlerden biri"). Wikipedia "Giresun
#   Island" (Aretias; Apollonios'un Argonautika'sı; "Fierce birds using arrow-like feathers fought against the troops
#   but were frightened away with the sound of swords clanging on shields").
KIRAZ_YAKIN = 'File:Bing Cherries (USDA ARS).jpg'
KIRAZ_SEPET = 'File:Sweet cherries in basket 2018 G1.jpg'
KIRAZ_AGAC = 'File:Frühling blühender Kirschenbaum.jpg'
KIRAZ_KASA = 'File:Melitopol Cherry.jpg'
KENT = 'File:Giresun-kalesi-sehir-merkezi-manzarasi-gedikkaya-tarafi-1.jpg'
ADA_TEPE = 'File:Insel von Giresun.jpg'
FINDIK = 'File:Hazelnuts.jpg'
FINDIK_DAL = 'File:Corylus avellana - Hazelnut 06.jpg'
FINDIK_IC = 'File:Hazelnuts (Corylus avellana) - whole with kernels.jpg'
FINDIK_DAL2 = 'File:Corylus avellana - Hazelnut 02.jpg'
SEBIN_KENT = 'File:Şebinkarahisar, Giresun 2017-07-02 01-2.jpg'
SEBIN_KALE = 'File:Castle of Şebinkarahisar, Giresun 2019-02.jpg'
SEBIN_PANO = 'File:Castle of Şebinkarahisar, Giresun.JPG'
ADA_HAVA = 'File:Giresun Ada.jpg'
ADA_KIYI = 'File:Island of Giresun - Giresun Adası 02.JPG'
ADA_UZAK = 'File:Giresun Adasi (Amazon Island) Giresun Turkey.jpg'
ARGO_GEMI = 'File:The Argonauts led by Minerva MET DP827752.jpg'
HERKUL = "File:Hercules Fighting Aboard The Argonauts' Ship MET DP855013.jpg"
ADA_MARTI = 'File:Giresun Kalesi.jpg'
ADA_GUNBATIMI = 'File:Karabedir, 28900 Keşap-Giresun, Turkey - panoramio.jpg'

BOLUM = dict(
    kimlik='il28_giresun',
    zaman='2026-12-31 12:00',
    baslik='28 Giresun: Kiraz mı Giresun’dan, Giresun mu kirazdan?',
    bicim='belgesel',
    ses='Puck',
    hiz=1.08,
    stil='',
    plaka='28',
    il='Giresun',
    renk='#FF4D6D',
    sonraki=('29', 'Gümüşhane'),
    vuruslar=[
        Vurus('Kiraz mı Giresun’dan geliyor, Giresun mu kirazdan? Cevabı videonun sonunda.',
              kanca=['KİRAZ MI', '*GİRESUN MU?*'],
              gorsel=[Foto(KIRAZ_YAKIN, odak=(0.5, 0.4), zoom=(1.0, 1.12)),
                      Foto(KENT, odak=(0.45, 0.55), zoom=(1.0, 1.1), kel='Giresun mu')]),
        Vurus('Plaka yirmi sekiz: Giresun. İşte bilmediğin beş şey.',
              harita=True,
              gorsel=[Foto(ADA_TEPE, odak=(0.5, 0.45), zoom=(1.0, 1.1), kel='İşte')]),
        Vurus('Bir. Dünya fındığının yaklaşık yüzde altmış sekizi Türkiye’den çıkıyor. '
              'Giresun’un tombul fındığı da Avrupa Birliği’nde tescilli.',
              baslik='Fındığın memleketi',
              gorsel=[Foto(FINDIK, odak=(0.5, 0.5), zoom=(1.0, 1.12)),
                      Foto(FINDIK_DAL, odak=(0.5, 0.5), zoom=(1.0, 1.1), kel='Türkiye’den'),
                      Foto(FINDIK_IC, odak=(0.55, 0.55), zoom=(1.0, 1.1), kel='tombul'),
                      Foto(FINDIK_DAL2, odak=(0.5, 0.5), zoom=(1.0, 1.1), kel='Avrupa Birliği’nde')],
              sayi=Sayi(68, 'dünya fındığı Türkiye’den', kel='yüzde', onek='%')),
        Vurus('İki. Şebinkarahisar, bin dokuz yüz otuz üçe kadar ayrı bir ildi. '
              'Şap madeni yüzünden ona Şapkarahisar da denirdi.',
              baslik='Bir zamanlar il',
              gorsel=[Konum('Şebinkarahisar', 40.2886, 38.4233),
                      Foto(SEBIN_KENT, odak=(0.62, 0.35), zoom=(1.0, 1.1), kel='bin'),
                      Foto(SEBIN_KALE, odak=(0.42, 0.42), zoom=(1.0, 1.1), kel='Şap'),
                      Foto(SEBIN_PANO, odak=(0.35, 0.4), zoom=(1.0, 1.1), kel='Şapkarahisar')],
              sayi=Sayi(yazi='1933', etiket='il iken Giresun’a bağlandı', kel='bin')),
        Vurus('Üç. Giresun Adası, Doğu Karadeniz’in insan yaşayabilen tek adası. '
              'Her yirmi Mayıs’ta kayıklarla etrafı dolaşılıp dilek tutulur.',
              baslik='Tek ada',
              gorsel=[Foto(ADA_HAVA, odak=(0.45, 0.5), zoom=(1.0, 1.1)),
                      Foto(ADA_KIYI, odak=(0.27, 0.5), zoom=(1.15, 1.3), kel='insan'),
                      Foto(ADA_TEPE, odak=(0.55, 0.45), zoom=(1.2, 1.32), kel='yirmi'),
                      Foto(ADA_HAVA, odak=(0.45, 0.45), zoom=(1.3, 1.42), kel='dilek')],
              sayi=Sayi(yazi='20 MAYIS', etiket='Aksu Şenliği’nde dilek günü', kel='yirmi')),
        Vurus('Ama asıl sürpriz sonda. Dört. Antik bir destana göre, Altın Post’u arayan Argonotlar '
              'bu adada ok gibi tüy fırlatan kuşlarla savaştı.',
              baslik='Argonotların adası',
              gorsel=[Foto(ADA_UZAK, odak=(0.46, 0.5), zoom=(1.3, 1.45)),
                      Foto(ARGO_GEMI, odak=(0.5, 0.45), zoom=(1.0, 1.1), kel='Antik'),
                      Foto(HERKUL, odak=(0.5, 0.45), zoom=(1.0, 1.1), kel='Altın'),
                      Foto(ADA_MARTI, odak=(0.6, 0.5), zoom=(1.0, 1.1), kel='ok')]),
        Vurus('Ve beş. Giresun’un eski adı Kerasus, kirazdan geliyor. '
              'Rivayete göre kiraz, Avrupa’ya da buradan gitti. İngilizce cherry bile aynı kökten!',
              baslik='Kirazın adı',
              gorsel=[Foto(KENT, odak=(0.5, 0.5), zoom=(1.2, 1.32)),
                      Foto(KIRAZ_SEPET, odak=(0.5, 0.5), zoom=(1.0, 1.1), kel='kirazdan'),
                      Foto(KIRAZ_AGAC, odak=(0.5, 0.45), zoom=(1.0, 1.1), kel='Avrupa’ya'),
                      Foto(KIRAZ_KASA, odak=(0.5, 0.5), zoom=(1.0, 1.1), kel='cherry')],
              sayi=Sayi(yazi='KERASUS', etiket='Giresun’un eski adı: kirazlık', kel='Kerasus')),
        Vurus('Giresunlu bir arkadaşına gönder, bakalım biliyor mu? Yarın plaka yirmi dokuz: Gümüşhane.',
              kapanis=True,
              gorsel=[Foto(ADA_GUNBATIMI, odak=(0.5, 0.55), zoom=(1.0, 1.1))]),
    ],
    aciklama='''Kiraz mı Giresun’dan geliyor, Giresun mu kirazdan? 🍒 Plaka 28: Giresun!

1️⃣ Dünya fındık üretiminin yaklaşık %68’i Türkiye’den (2021/22 sezonu). Giresun Tombul Fındığı 2022’de Avrupa Birliği’nde korumalı menşe adıyla tescil edildi.
2️⃣ Bugün Giresun’un ilçesi olan Şebinkarahisar, Cumhuriyet’in ilk yıllarında ayrı bir ildi; 1933’te Giresun’a bağlandı. Osmanlı döneminde şap madeni yüzünden Şapkarahisar diye de anılırdı.
3️⃣ 40 dönümlük Giresun Adası, Doğu Karadeniz’in insan yaşayabilen tek adası. Her yıl 20 Mayıs’taki Aksu Şenliği’nde kayıklarla adanın çevresi dolaşılır, dilek tutulur.
4️⃣ Adanın antik adı Aretias (Ares Adası). Apollonios’un Argonautika destanına göre Altın Post’u arayan Argonotlar buraya uğradı ve ok gibi tüy fırlatan kuşlarla karşılaştı; kılıçlarını kalkanlarına vurup kuşları kaçırdılar.
5️⃣ Giresun’un eski adı Kerasus. Rivayete göre bu ad, çevrede bol yetişen kirazdan geliyor ve Romalı komutan Lucullus kirazı buradan Roma’ya götürdü. İngilizce “cherry”, Fransızca “cerise” ve Türkçe “kiraz” aynı kökten: Yunanca “kerasos”! 🍒

Giresunlu bir arkadaşına gönder 📤
Yarın: Plaka 29 Gümüşhane. Takip et: @hertelden.60snbilgi''',
    etiketler=['#giresun', '#kiraz', '#plakaplakatürkiye', '#türkiye', '#hertelden'],
    ilk_yorum='Giresun’da en sevdiğin yer neresi? Ada mı, kale mi, yayla mı?',
)
