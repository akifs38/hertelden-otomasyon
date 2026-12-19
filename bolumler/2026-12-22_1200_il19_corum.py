from belgesel import *

# Fotoğraflar: Wikimedia Commons (lisans ve yazar açıklamaya otomatik eklenir)
# Kaynaklar: Leblebi: Çorum İl Kültür ve Turizm Müdürlüğü "Production of Chickpeas" (yaklaşık 1,5 ay, 3 kavurma);
#   coğrafi işaret 2002: Çorum Ticaret Borsası (AA, Sözcü 8.10.2022).
#   Gölpınar Hitit Barajı: AA (Habertürk 25.11.2024, ICID listesi), Biblical Archaeology Society 7.11.2012.
#   Hattuşa: UNESCO Dünya Mirası Listesi (377, 1986); Kültür Varlıkları ve Müzeler GM (Google Arts & Culture, Dünya Belleği 2001).
#   Güneş kursları: E. Akurgal, "Hattiler, Hititler ve Güneş Kursu", Belleten 41/162 (1977).
#   Kadeş Antlaşması: Euronews 21.9.2026, Hürriyet Daily News 23.9.2026 (Kültür ve Turizm Bakanlığı duyurusu).
BM = 'File:United Nations Secretariat Building.jpg'
KADES = 'File:Kadesh Treaty, written in Akkadian. 1269 BCE. From Boğazköy, Turkey. Clay tablet. Museum of the Ancient Orient, Istanbul, Turkey.jpg'
KADES1 = 'File:1. Part of the clay tablet of Kadesh Treaty, written in Akkadian. 1269 BCE. From Boğazköy, Turkey. Clay tablet. Museum of the Ancient Orient, Istanbul, Turkey.jpg'
KADES2 = 'File:2. Part of the clay tablet of Kadesh Treaty, written in Akkadian. 1269 BCE. From Boğazköy, Turkey. Clay tablet. Museum of the Ancient Orient, Istanbul, Turkey.jpg'
SAAT = 'File:Çorum Clock Tower 0711.jpg'
SAAT_GECE = 'File:Clock Tower of Çorum.jpg'
LEBLEBI = 'File:Roasted chickpeas.jpg'
ALACA = 'File:Sphinx Gate, Alaca Höyük 02.jpg'
BARAJ = 'File:AlacaStauseeGesamt2.jpg'
KANAL = 'File:AlacaStaudamm7.jpg'
SUR = 'File:Reconstructed City Wall, Hattusa, Boğazkale, Çorum, Turkey 06.jpg'
ASLAN = 'File:Lion Gate, Hattusa 03.jpg'
YAZILI = 'File:Chamber A, Yazilikaya 01.jpg'
SIHHIYE = 'File:Ankara 4P5C4576 (40679437270).jpg'
GUNES = 'File:Sundisk Alacahoyuk.jpg'
STANDART = 'File:AlacaStandarte.jpg'
GEYIK = 'File:AlacaStandarteHirsch.jpg'
BUYUKKALE = 'File:Ḫattuša Büyükkale 13.jpg'

BOLUM = dict(
    kimlik='il19_corum',
    zaman='2026-12-22 12:00',
    baslik='19 Çorum: BM’deki tabletin aslı Çorum’dan',
    bicim='belgesel',
    ses='Puck',
    hiz=1.08,
    stil='',
    plaka='19',
    il='Çorum',
    renk='#F59E0B',
    sonraki=('20', 'Denizli'),
    vuruslar=[
        Vurus('Birleşmiş Milletler’deki bir tabletin aslı Çorum’dan çıktı. Üzerinde ne yazıyor? Cevabı videonun sonunda.',
              kanca=['BM’DEKİ TABLET', '*ÇORUM’DAN!*'],
              gorsel=[Foto(BM, odak=(0.5, 0.3), zoom=(1.0, 1.1)),
                      Foto(KADES, odak=(0.5, 0.22), zoom=(1.0, 1.12), kel='tabletin'),
                      Foto(KADES1, odak=(0.5, 0.45), zoom=(1.05, 1.15), kel='Cevabı')]),
        Vurus('Plaka on dokuz: Çorum. İşte bilmediğin beş şey.',
              harita=True,
              gorsel=[Foto(SAAT, odak=(0.5, 0.3), zoom=(1.0, 1.1), kel='İşte')]),
        Vurus('Bir. Çorum leblebisi yaklaşık bir buçuk ayda hazırlanıyor. '
              'Nohut üç kez kavrulup aralarda günlerce dinlendiriliyor.',
              baslik='1,5 ayda leblebi',
              gorsel=[Foto(LEBLEBI, odak=(0.5, 0.5), zoom=(1.0, 1.1)),
                      Foto(LEBLEBI, odak=(0.3, 0.35), zoom=(1.35, 1.45), kel='Nohut'),
                      Foto(LEBLEBI, odak=(0.7, 0.7), zoom=(1.6, 1.7), kel='günlerce')],
              sayi=Sayi(yazi='1,5', etiket='ay sürüyor', kel='bir buçuk')),
        Vurus('İki. Alacahöyük’ün yanında üç bin yılı aşkın bir Hitit barajı var. '
              'Hâlâ su tutuyor ve tarlaları suluyor!',
              baslik='3.000 yıllık baraj',
              gorsel=[Foto(ALACA, odak=(0.3, 0.45), zoom=(1.0, 1.12)),
                      Foto(BARAJ, odak=(0.55, 0.55), zoom=(1.0, 1.1), kel='Hitit'),
                      Konum('Gölpınar Barajı', 40.2236, 34.7081, kel='Hâlâ'),
                      Foto(KANAL, odak=(0.5, 0.5), zoom=(1.0, 1.12), kel='tarlaları')],
              sayi=Sayi(3000, 'yıllık Hitit barajı', kel='üç bin', sonek='+')),
        Vurus('Üç. Hititlerin başkenti Hattuşa da burada. '
              'Aslanlı Kapı’sıyla bin dokuz yüz seksen altıdan beri UNESCO Dünya Mirası.',
              baslik='Hititlerin başkenti',
              gorsel=[Foto(SUR, odak=(0.5, 0.4), zoom=(1.0, 1.12)),
                      Konum('Hattuşa', 40.0190, 34.6150, kel='Hattuşa'),
                      Foto(ASLAN, odak=(0.45, 0.5), zoom=(1.0, 1.12), kel='Aslanlı'),
                      Foto(YAZILI, odak=(0.35, 0.5), zoom=(1.0, 1.12), kel='UNESCO')],
              sayi=Sayi(yazi='1986', etiket='UNESCO Dünya Mirası', kel='bin dokuz')),
        Vurus('Ama asıl sürpriz sonda. Dört. Ankara’nın simgesi Hitit güneşi aslında Alacahöyük’te bulundu. '
              'Üstelik Hititlerden de eski, Hattilerden kalma!',
              baslik='“Hitit güneşi” Çorumlu',
              gorsel=[Foto(SIHHIYE, odak=(0.68, 0.4), zoom=(1.0, 1.12)),
                      Foto(GUNES, odak=(0.5, 0.45), zoom=(1.0, 1.1), kel='Alacahöyük’te'),
                      Foto(STANDART, odak=(0.5, 0.45), zoom=(1.0, 1.1), kel='Hititlerden'),
                      Foto(GEYIK, odak=(0.5, 0.3), zoom=(1.0, 1.1), kel='Hattilerden')],
              sayi=Sayi(yazi='4.000+', etiket='yıllık, Hatti dönemi', kel='eski')),
        Vurus('Ve beş. O tablet, Hititlerle Mısır arasındaki Kadeş Antlaşması! '
              'Bilinen en eski barış antlaşmalarından. Bu yıl Hattuşa’da yeni bir parçası bulundu.',
              baslik='BM’deki Çorum tableti',
              gorsel=[Foto(KADES2, odak=(0.5, 0.45), zoom=(1.0, 1.12)),
                      Foto(KADES, odak=(0.5, 0.22), zoom=(1.0, 1.1), kel='Kadeş'),
                      Foto(BM, odak=(0.5, 0.4), zoom=(1.0, 1.1), kel='Bilinen'),
                      Foto(BUYUKKALE, odak=(0.45, 0.5), zoom=(1.0, 1.12), kel='Bu yıl')],
              sayi=Sayi(yazi='MÖ 1259', etiket='Hitit–Mısır barışı', kel='Kadeş')),
        Vurus('Çorumlu bir arkadaşına gönder, bakalım biliyor mu? Yarın plaka yirmi: Denizli.',
              kapanis=True,
              gorsel=[Foto(SAAT_GECE, odak=(0.5, 0.35), zoom=(1.0, 1.1))]),
    ],
    aciklama='''Birleşmiş Milletler’deki bir tabletin aslı Çorum’dan çıktı! 📜 Plaka 19: Çorum!

1️⃣ Çorum İl Kültür ve Turizm Müdürlüğü’ne göre geleneksel Çorum leblebisi yaklaşık 1,5 ayda hazırlanıyor: nohut 3 kez kavruluyor, aralarda çuvallarda ve toprakla kireçli zeminde dinlendiriliyor. Çorum leblebisi 2002’den beri coğrafi işaretli.
2️⃣ Alacahöyük ören yerinin hemen yanındaki Gölpınar Hitit Barajı MÖ 13. yüzyıldan kalma. 2002-2007’de onarıldı, bugün hâlâ su tutuyor ve tarlaları suluyor. 2024’te Dünya Mirası Sulama Yapıları listesine (ICID) alındı.
3️⃣ Hitit İmparatorluğu’nun başkenti Hattuşa (Boğazkale), Aslanlı Kapı’sı ve Yazılıkaya kaya tapınağıyla 1986’dan beri UNESCO Dünya Mirası Listesi’nde. Burada bulunan çivi yazılı tabletler de 2001’de UNESCO Dünya Belleği’ne girdi.
4️⃣ Ankara’nın simgesi “Hitit güneşi” anıtı, Alacahöyük kazılarında bulunan tunç güneş kurslarından esinlenerek yapıldı. Bu kurslar Hititlerden önce, MÖ 2500-2000 arasında yaşamış Hattilere ait. Asılları Ankara’daki Anadolu Medeniyetleri Müzesi’nde.
5️⃣ Hitit Kralı III. Hattuşili ile Mısır Firavunu II. Ramses arasında yaklaşık MÖ 1259’da yapılan Kadeş Antlaşması, bilinen en eski yazılı barış antlaşmalarından biri. Hitit nüshasının tabletleri Hattuşa’da bulundu; bir kopyası New York’taki BM Genel Merkezi’nde sergileniyor. Eylül 2026’da Büyükkale’de antlaşmanın yeni bir parçası bulunduğu duyuruldu.

Çorumlu bir arkadaşına gönder 📤
Yarın: Plaka 20 Denizli. Takip et: @hertelden.60snbilgi''',
    etiketler=['#çorum', '#hititler', '#plakaplakatürkiye', '#türkiye', '#hertelden'],
    ilk_yorum='Kadeş Antlaşması’nın Çorum’da bulunduğunu biliyor muydun? Çorum’da en sevdiğin yer neresi?',
)
