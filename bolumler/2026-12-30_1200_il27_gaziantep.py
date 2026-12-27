from belgesel import *

# Fotoğraflar: Wikimedia Commons (lisans ve yazar açıklamaya otomatik eklenir)
# Kaynaklar: Antep baklavası: Hürriyet Daily News 19.12.2013 ("Gaziantep baklava became the first ever Turkish product
#   registered in the European Commission list of protected designations of origins and protected geographical
#   indications"); AB Türkiye Delegasyonu (eeas.europa.eu, 31.7.2025: "Gaziantep Baklavası’na 2013 yılında AB'nin
#   korumalı mahreç adı (PGI) statüsü verildi"); Yeni Asır 12.12.2026 ("ilk ürünü, 2013'te tescillenen Antep
#   baklavası"); TRT Haber/AA 28.10.2025 ("AB nezdinde Türkiye'nin tescillenen ilk ürünü baklava"; Gaziantep
#   UNESCO gastronomi ağına giren ilk Türk kenti). UNESCO: Hürriyet Daily News 13.12.2015, Bianet 14.12.2015.
#   Menengiç kahvesi: AB Türkiye Delegasyonu ("Yabani Antep fıstığından yapılan Gaziantep Menengiç Kahvesi 2024’te
#   AB'nin Korumalı Menşe Adı (PDO) statüsünü kazandı"); Türkiye Gazetesi 2.12.2024 ("Yabani fıstık ağacının meyvesi
#   olan menengiçlerin toplanıp yıkanıp kurutulmasının ardından kavrularak çekilmesi ile elde edilen").
#   Çingene Kızı: NTV 7.12.2018 (Bowling Green State University'deki parçalar 27 Kasım 2018'de Türkiye'ye döndü);
#   Habertürk 25.5.2026 ("2018 yılında ABD Bowling Green Üniversitesinden iadesi sağlanan diğer 12 parça", 13. parça
#   Mayıs 2026'da döndü). Kaçırılma tarihi kaynaklarda farklı (1960'lar / 1998), o yüzden seste yok.
#   Yesemek: KTB Türkiye Müzeleri, turkishmuseums.com ("the largest quarry and sculpture workshop in the Near East",
#   "more than 300 sketches of sculptures", Hitit kralı I. Šuppiluliuma döneminde başladı, İslahiye'nin 22 km
#   güneydoğusu); Wikipedia "Yesemek Quarry and Sculpture Workshop" (36.8931, 36.7444; çoğu sfenks ve aslan).
#   Gazi unvanı: Yakar & Gezginci 2021, DergiPark ("Büyük Millet Meclisi'nin 6 Şubat 1921'de aldığı bir kararla
#   Antep'e "Gazi" unvanı verilmiştir"; kent içi savaş 1 Nisan 1920, düşüş 9 Şubat 1921); TÜBA Üzüm (1 Nisan 1920).
#   Süre kaynaklarda "on ay" / "yaklaşık 11 ay"; 1 Nisan 1920 – 9 Şubat 1921 ≈ 10 ay, seste "on ay".
BAKLAVA_YAKIN = 'File:Beqlewe.jpg'
BAKLAVA_VITRIN = 'File:Baklava and Pistachios for Sale - Gaziantep (Antep) - Turkey (5768990270) (2).jpg'
BAKLAVA_MUZE = 'File:Bayazhan Gaziantep City Museum 2143.jpg'
KALE = 'File:Gaziantep Castle in 2018.jpg'
KALE_KULE = 'File:Gaziantep Kalesi 4696.jpg'
KALE_YAMAC = 'File:Gaziantep Castle view from outside in 2004 8337.jpg'
KALE_AGAC = 'File:Gaziantep Kalesi (Gaziantep Castle).jpg'
MENENGIC = 'File:Terebinth coffee - Menengiç kahvesi.jpg'
MENENGIC_MEYVE = 'File:Kezwan.JPG'
CINGENE = 'File:Antep 1250575b.jpg'
CINGENE_YAKIN = 'File:Gaziantep Zeugma museum Gypsy Girl mosaic Gypsy mosaic in 2019 4109.jpg'
CINGENE_VITRIN = 'File:Gaziantep Zeugma museum Gypsy Girl mosaic Gypsy mosaic in 2019 4114.jpg'
ZEUGMA_SALON = 'File:Gaziantep Zeugma Mozaik Müzesi TÜRKİYE - panoramio (4).jpg'
YESEMEK = 'File:Yesemekgesamt.jpg'
SFENKS = 'File:Sphinx provenant de Yesemek, AO 8189 (1786).jpg'
SFENKS2 = 'File:Sphinx provenant de Yesemek, AO 8190 (1782).jpg'
RUMKALE = 'File:Rumkale 25 05 2010 Burg.jpg'

BOLUM = dict(
    kimlik='il27_gaziantep',
    zaman='2026-12-30 12:00',
    baslik='27 Gaziantep: Antep baklavasının Avrupa’daki ilki',
    bicim='belgesel',
    ses='Puck',
    hiz=1.08,
    stil='',
    plaka='27',
    il='Gaziantep',
    renk='#9BE15D',
    sonraki=('28', 'Giresun'),
    vuruslar=[
        Vurus('Antep baklavası Avrupa’da bir ilke imza attı. Nedir o? Cevabı videonun sonunda.',
              kanca=['ANTEP BAKLAVASI', '*AVRUPA’DA İLK!*'], kanca_y=1300,
              gorsel=[Foto(BAKLAVA_YAKIN, odak=(0.45, 0.42), zoom=(1.0, 1.12)),
                      Foto(BAKLAVA_YAKIN, odak=(0.5, 0.45), zoom=(1.3, 1.42), kel='Nedir')]),
        Vurus('Plaka yirmi yedi: Gaziantep. İşte bilmediğin beş şey.',
              harita=True,
              gorsel=[Foto(KALE, odak=(0.45, 0.4), zoom=(1.0, 1.1), kel='İşte')]),
        Vurus('Bir. Menengiç kahvesinin adı kahve, ama içinde hiç kahve yok. '
              'Yabani fıstık ağacının meyvesi kavrulup öğütülüyor.',
              baslik='Kahvesiz kahve',
              gorsel=[Foto(MENENGIC, odak=(0.45, 0.5), zoom=(1.0, 1.12)),
                      Foto(MENENGIC, odak=(0.45, 0.45), zoom=(1.3, 1.4), kel='ama'),
                      Foto(MENENGIC_MEYVE, odak=(0.5, 0.5), zoom=(1.0, 1.12), kel='Yabani'),
                      Foto(MENENGIC_MEYVE, odak=(0.5, 0.45), zoom=(1.3, 1.42), kel='kavrulup')],
              sayi=Sayi(yazi='%0 KAHVE', etiket='yabani fıstık meyvesinden', kel='hiç')),
        Vurus('İki. Zeugma’nın ünlü Çingene Kızı mozaiğinden kaçırılan on iki parça, yıllarca Amerika’da kaldı. '
              'İki bin on sekizde eve döndüler.',
              baslik='Çingene Kızı’nın dönüşü',
              gorsel=[Foto(CINGENE, odak=(0.5, 0.45), zoom=(1.0, 1.1)),
                      Foto(CINGENE_YAKIN, odak=(0.5, 0.45), zoom=(1.0, 1.1), kel='on iki'),
                      Foto(ZEUGMA_SALON, odak=(0.5, 0.5), zoom=(1.0, 1.1), kel='Amerika’da'),
                      Foto(CINGENE_VITRIN, odak=(0.5, 0.45), zoom=(1.0, 1.1), kel='İki bin')],
              sayi=Sayi(12, 'parça ABD’den döndü (2018)', kel='on iki')),
        Vurus('Üç. İslahiye’deki Yesemek, Yakın Doğu’nun en büyük heykel atölyesi. '
              'Hitit döneminden üç yüzü aşkın heykel taslağı var.',
              baslik='Dev heykel atölyesi',
              gorsel=[Konum('Yesemek', 36.8931, 36.7444),
                      Foto(YESEMEK, odak=(0.55, 0.6), zoom=(1.0, 1.08), kel='Yakın'),
                      Foto(SFENKS, odak=(0.5, 0.42), zoom=(1.0, 1.1), kel='Hitit'),
                      Foto(SFENKS2, odak=(0.5, 0.4), zoom=(1.0, 1.1), kel='taslağı')],
              sayi=Sayi(300, 'heykel taslağı', kel='üç yüzü', sonek='+')),
        Vurus('Ama asıl sürpriz sonda. Dört. Antep, işgale karşı on ay direndi. '
              'Büyük Millet Meclisi de şehre Gazi unvanını verdi.',
              baslik='Adındaki “Gazi”',
              gorsel=[Foto(KALE_AGAC, odak=(0.6, 0.55), zoom=(1.0, 1.1)),
                      Foto(KALE_KULE, odak=(0.5, 0.5), zoom=(1.0, 1.1), kel='Dört'),
                      Foto(KALE_YAMAC, odak=(0.55, 0.4), zoom=(1.0, 1.1), kel='direndi'),
                      Foto(KALE, odak=(0.4, 0.35), zoom=(1.25, 1.35), kel='Gazi')],
              sayi=Sayi(yazi='1921', etiket='TBMM “Gazi” unvanını verdi', kel='Gazi')),
        Vurus('Ve beş. Antep baklavası, Avrupa Birliği’nde tescil edilen ilk Türk ürünü oldu. '
              'Avrupa’da o adı yalnızca Gaziantep’in baklavası taşıyabilir!',
              baslik='Avrupa’da bir ilk',
              gorsel=[Foto(BAKLAVA_VITRIN, odak=(0.5, 0.55), zoom=(1.0, 1.1)),
                      Foto(BAKLAVA_YAKIN, odak=(0.45, 0.45), zoom=(1.0, 1.12), kel='ilk'),
                      Foto(BAKLAVA_MUZE, odak=(0.5, 0.5), zoom=(1.0, 1.1), kel='yalnızca'),
                      Foto(BAKLAVA_VITRIN, odak=(0.5, 0.7), zoom=(1.25, 1.35), kel='baklavası taşıyabilir')],
              sayi=Sayi(yazi='2013', etiket='AB’de tescilli ilk Türk ürünü', kel='ilk')),
        Vurus('Gaziantepli bir arkadaşına gönder, bakalım biliyor mu? Yarın plaka yirmi sekiz: Giresun.',
              kapanis=True,
              gorsel=[Foto(RUMKALE, odak=(0.5, 0.5), zoom=(1.0, 1.1))]),
    ],
    aciklama='''Antep baklavası Avrupa’da bir ilke imza attı. Nedir o? 🤔 Plaka 27: Gaziantep!

1️⃣ Menengiç kahvesinin adı kahve ama içinde kahve yok: yabani fıstık ağacının (menengiç) meyvesi toplanıp kurutuluyor, kavrulup öğütülüyor. “Gaziantep Menengiç Kahvesi” 2024’te AB’de tescil edildi.
2️⃣ Zeugma’nın ünlü Çingene Kızı mozaiğinden kaçırılan 12 parça yıllarca ABD’deki Bowling Green Üniversitesi’nde kaldı ve 2018’de Türkiye’ye döndü. 13. parça da 2026’da geri getirildi.
3️⃣ İslahiye’deki Yesemek, Yakın Doğu’nun en büyük antik taş ocağı ve heykel atölyesi. Hitit döneminde başlayan atölyede 300’ü aşkın heykel taslağı var; çoğu aslan ve sfenks.
4️⃣ Antep, 1 Nisan 1920’den 9 Şubat 1921’e kadar Fransız işgaline karşı yaklaşık 10 ay direndi. TBMM 6 Şubat 1921’de şehre “Gazi” unvanını verdi.
5️⃣ Antep baklavası 2013’te Avrupa Birliği’nde coğrafi işaretle (PGI) tescil edilen ilk Türk ürünü oldu. Gaziantep 2015’te UNESCO Yaratıcı Şehirler Ağı’na gastronomi dalında giren ilk Türk kenti! 😋

Gaziantepli bir arkadaşına gönder 📤
Yarın: Plaka 28 Giresun. Takip et: @hertelden.60snbilgi''',
    etiketler=['#gaziantep', '#baklava', '#plakaplakatürkiye', '#türkiye', '#hertelden'],
    ilk_yorum='Gaziantep’te en sevdiğin lezzet hangisi? Baklava mı, beyran mı?',
)
