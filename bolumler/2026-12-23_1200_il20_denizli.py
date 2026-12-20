from belgesel import *

# Fotoğraflar: Wikimedia Commons (lisans ve yazar açıklamaya otomatik eklenir)
# Kaynaklar: Denizli horozu: Denizli İl Kültür ve Turizm Müdürlüğü "Denizli Rooster" (ilk yılında 20 sn, sonra uzar).
#   Pamukkale: UNESCO Dünya Mirası 485 (1988); travertenler ~160 m yükseklik, kalsiyum karbonat çökelmesi (Wikipedia "Pamukkale").
#   Antik Havuz: MS 692 depreminde devrilen sütunlar, yaz kış 36 °C, Kleopatra rivayeti (AA/Habertürk 8.1.2018, DHA/NTV 2.9.2020).
#   Taş testeresi: Ritti, Grewe, Kessener 2007, Journal of Roman Archaeology 20 (M. Aurelius Ammianos lahdi, MS 3. yy'ın 2. yarısı).
#   Plüton Kapısı: Strabon; F. D'Andria 2013; Pfanz vd. 2018, Archaeological and Anthropological Sciences
#   (Archaeology Magazine 16.2.2018, CNN 9.3.2018: mağara içinde CO2 %91'e kadar, şafakta zeminde birikiyor).
# Not: Ammianos lahdindeki kabartmanın Commons'ta fotoğrafı yok; 4. bilgide Hierapolis nekropolünden başka lahitler görünüyor.
KAPI = "File:Plutonium (Pluto's Gate) in Hierapolis 01.jpg"
KAPI2 = ("File:The Plutonium (Pluto's Gate), a sacred cave believed to be an entrance to the underworld and the oldest "
         "local sanctuary, Hierapolis, Phrygia, Turkey (31528582034).jpg")
MAGARA = 'File:Plutonion in Hierapolis 3.jpg'
ARENA = 'File:Plutonion in Hierapolis 13.jpg'
PLUTON = 'File:Hierapolis Antik Kenti - Denizli, Türkiye 02.jpg'
PLUTON2 = 'File:Hierapolis Antik Kenti - Denizli, Türkiye 03.jpg'
SEHIR = 'File:TR Denizli asv2020-02 img11 view from Teleferik viewpoint.jpg'
HOROZ = 'File:TR Denizli asv2020-02 img13 The Rooster (cropped).jpg'
HOROZ_HAVUZ = 'File:Hierapolis Antique Pool and Statue of Denizli rooster.jpg'
DEV_HOROZ = 'File:Seyir Tepesi Şehir Ormanı Horoz Heykeli.jpg'
TRAVERTEN = 'File:Hot Springs of Pamukkale Turkey.jpg'
TRAVERTEN2 = 'File:Hot springs of Pamukkale edit cropped.JPG'
BEYAZ = 'File:TR Pamukkale White Terraces asv2020-02 img16.jpg'
HAVUZ = 'File:There is a separate fee to swim in this pool (15688236854).jpg'
HAVUZ2 = 'File:Cleopatra Antique pool (15688240214).jpg'
LAHIT = 'File:Necropolis of Hierapolis 02.jpg'
NEKROPOL = 'File:Ancient necropolis.jpg'
KUZEY = 'File:Hierapolis Northern Necropolis 5007.jpg'

BOLUM = dict(
    kimlik='il20_denizli',
    zaman='2026-12-23 12:00',
    baslik='20 Denizli: Cehennem Kapısı’nın sırrı',
    bicim='belgesel',
    ses='Puck',
    hiz=1.08,
    stil='',
    plaka='20',
    il='Denizli',
    renk='#5EEAD4',
    sonraki=('21', 'Diyarbakır'),
    vuruslar=[
        Vurus('Denizli’de, içine giren hayvanların öldüğü bir “Cehennem Kapısı” var. Sırrı ne? Cevabı videonun sonunda.',
              kanca=['DENİZLİ’DE', '*CEHENNEM KAPISI*'],
              gorsel=[Foto(KAPI, odak=(0.5, 0.28), zoom=(1.0, 1.14)),
                      Foto(MAGARA, odak=(0.55, 0.45), zoom=(1.0, 1.12), kel='Sırrı')]),
        Vurus('Plaka yirmi: Denizli. İşte bilmediğin beş şey.',
              harita=True,
              gorsel=[Foto(SEHIR, odak=(0.5, 0.55), zoom=(1.0, 1.1), kel='İşte')]),
        Vurus('Bir. Şehrin simgesi Denizli horozu, daha ilk yılında yirmi saniye ötüyor. Yaşlandıkça süre uzuyor.',
              baslik='Uzun öten horoz',
              gorsel=[Foto(HOROZ, odak=(0.62, 0.3), zoom=(1.0, 1.12)),
                      Foto(HOROZ_HAVUZ, odak=(0.3, 0.45), zoom=(1.0, 1.12), kel='horozu'),
                      Foto(DEV_HOROZ, odak=(0.62, 0.62), zoom=(1.0, 1.12), kel='Yaşlandıkça')],
              sayi=Sayi(20, 'saniye, daha ilk yılında', kel='yirmi', sonek=' sn')),
        Vurus('İki. Pamukkale kar değil, kireç! Sıcak sudan çöken kireç, yüz altmış metrelik teraslar oluşturmuş.',
              baslik='Kar değil, kireç',
              gorsel=[Foto(TRAVERTEN, odak=(0.5, 0.45), zoom=(1.0, 1.12)),
                      Konum('Pamukkale', 37.9204, 29.1212, kel='kireç'),
                      Foto(TRAVERTEN2, odak=(0.45, 0.5), zoom=(1.0, 1.12), kel='yüz')],
              sayi=Sayi(160, 'metrelik beyaz teraslar', kel='yüz altmış', sonek=' m')),
        Vurus('Üç. Antik Havuz’da, depremde yıkılan sütunların arasında yüzülüyor. '
              'Su yaz kış otuz altı derece; rivayete göre Kleopatra da yüzmüş.',
              baslik='Sütunların arasında yüz',
              gorsel=[Foto(HAVUZ, odak=(0.35, 0.55), zoom=(1.0, 1.12)),
                      Foto(HAVUZ2, odak=(0.45, 0.6), zoom=(1.0, 1.12), kel='sütunların'),
                      Foto(HAVUZ, odak=(0.5, 0.62), zoom=(1.3, 1.4), kel='Su'),
                      Foto(HAVUZ2, odak=(0.3, 0.65), zoom=(1.35, 1.45), kel='rivayete')],
              sayi=Sayi(36, 'derece, yaz kış', kel='otuz altı', sonek=' °C')),
        Vurus('Ama asıl sürpriz sonda. Dört. Hierapolis’te bir lahitte, suyla çalışan bir taş testeresi resmedilmiş: '
              'krank ve biyel kullanan bilinen en eski makine!',
              baslik='Bilinen en eski krank',
              gorsel=[Foto(NEKROPOL, odak=(0.5, 0.45), zoom=(1.0, 1.12)),
                      Foto(LAHIT, odak=(0.5, 0.5), zoom=(1.0, 1.12), kel='lahitte'),
                      Foto(LAHIT, odak=(0.5, 0.35), zoom=(1.3, 1.4), kel='testeresi'),
                      Foto(KUZEY, odak=(0.5, 0.55), zoom=(1.0, 1.12), kel='bilinen')],
              sayi=Sayi(1700, 'yıllık makine', kel='krank', sonek='+')),
        Vurus('Ve beş. Plüton Kapısı’nın sırrı, içinden sızan karbondioksit. '
              'Ağır gaz yerde birikiyor; başı yerdeki hayvanlar boğuluyor, ayaktaki rahipler kurtuluyordu.',
              baslik='Kapının sırrı: gaz',
              gorsel=[Foto(KAPI2, odak=(0.5, 0.45), zoom=(1.0, 1.12)),
                      Foto(MAGARA, odak=(0.45, 0.4), zoom=(1.0, 1.12), kel='içinden'),
                      Foto(ARENA, odak=(0.3, 0.5), zoom=(1.0, 1.12), kel='yerde'),
                      Foto(PLUTON2, odak=(0.5, 0.5), zoom=(1.0, 1.12), kel='ayaktaki')],
              sayi=Sayi(91, 'karbondioksit, mağara içi', kel='karbondioksit', onek='%')),
        Vurus('Denizlili bir arkadaşına gönder, bakalım biliyor mu? Yarın plaka yirmi bir: Diyarbakır.',
              kapanis=True,
              gorsel=[Foto(BEYAZ, odak=(0.5, 0.5), zoom=(1.0, 1.1))]),
    ],
    aciklama='''Denizli’de, içine giren hayvanların öldüğü bir “Cehennem Kapısı” var! 🔥 Plaka 20: Denizli!

1️⃣ Şehrin simgesi Denizli horozu. Denizli İl Kültür ve Turizm Müdürlüğü’ne göre horozlar ilk yıllarında 20 saniye ötüyor, sonraki yıllarda bu süre uzuyor. Ötüşün kalitesi süresinden de önemli sayılıyor.
2️⃣ Pamukkale’nin beyaz terasları kar değil, kireç (traverten). Kalsiyum karbonatlı sıcak su yüzeye çıkınca karbondioksitini kaybediyor ve kireç çöküyor. Terasların yüksekliği 160 metreyi buluyor. Hierapolis-Pamukkale 1988’den beri UNESCO Dünya Mirası.
3️⃣ Hierapolis’teki Antik Havuz, MS 692 depreminde devrilen sütunların arasında termal suyun birikmesiyle oluştu. Suyu yaz kış 36 derece. Rivayete göre Mısır Kraliçesi Kleopatra da burada yüzmüş.
4️⃣ Hierapolis’te değirmenci Marcus Aurelius Ammianos’un lahdinde, su çarkıyla çalışan bir taş testeresinin kabartması var (MS 3. yüzyılın ikinci yarısı). Krank ve biyeli birlikte kullanan bilinen en eski makine sayılıyor.
5️⃣ Hierapolis’teki Plutonion, yeraltı tanrısı Plüton’a adanmış bir mağara. Antik yazar Strabon, içine giren hayvanların hemen öldüğünü yazmıştı; 2013’te İtalyan arkeolog Francesco D’Andria’nın ekibi tarafından yeniden bulundu. 2018’deki bir araştırmaya göre mağaradan sızan karbondioksitin oranı içeride %91’e çıkıyor. Havadan ağır olan gaz özellikle gece ve şafakta zeminde birikiyor: başı yerdeki hayvanlar boğuluyor, ayakta duran rahipler ise gazın üstünde kalıyordu.

Denizlili bir arkadaşına gönder 📤
Yarın: Plaka 21 Diyarbakır. Takip et: @hertelden.60snbilgi''',
    etiketler=['#denizli', '#pamukkale', '#plakaplakatürkiye', '#türkiye', '#hertelden'],
    ilk_yorum='Pamukkale’ye hiç gittin mi? Denizli’de en sevdiğin yer neresi?',
)
