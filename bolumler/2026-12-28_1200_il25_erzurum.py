from belgesel import *

# Fotoğraflar: Wikimedia Commons (lisans ve yazar açıklamaya otomatik eklenir)
# Kaynaklar: Tortum: Wikipedia "Tortum Waterfall" ("tallest waterfall in Turkey", 48 m; göl bir heyelanın vadiyi
#   kapatmasıyla oluştu, "the water sought a new outlet over a fault with a drop of 48m"; 1960'tan beri santral suyu
#   kanallarla alıyor, şelale bol suyu yalnızca mayıs–haziranda görüyor); NTV / AA 7.5.2018 ("yurdun en yüksek şelalesi",
#   48 m yükseklik, 21 m genişlik; 18. yüzyıldaki heyelan). Heyelanın tarihi kaynaklarda farklı, o yüzden seste yok.
#   "En yüksek" iddiası tartışmalı olabileceği için seste "en büyüklerinden biri" denildi.
#   Oltu taşı: Türk Patent coğrafi işaret belgesi No. 192 (Oltu Taşı, mahreç işareti, koruma 19.3.2012; "bir cins
#   jayettir"; "yer kabuğundan çıkarıldığında çok yumuşak ... hava ile temas ettiğinde sertleşen"; işlenene kadar toprak
#   altında ya da suda saklanır; tespih, takı ve süs eşyası); Wikipedia "Oltu stone" (aynı bilgi).
#   Narman: Habertürk 5.11.2024 ve 6.12.2019 (DHA), NTV/İHA 2.12.2024 ("kırmızı periler diyarı"; rengi demirin
#   oksitlenmesinden, Fe2O3; tortul kayaçlar, Kapadokya'daki volkanik oluşumlardan farklı; 62 km uzunluğunda üç vadi;
#   Çevre ve Şehircilik Bakanlığı 2019 kararıyla doğal sit). Yaş kaynaklarda çelişkili (2,5 milyon / 300 milyon), kullanılmadı.
#   Soğuk: MGM Resmi İklim İstatistikleri Erzurum (1929–2025; en düşük sıcaklık Aralık -37,2 °C); Wikipedia "Erzurum"
#   ("The coldest recorded temperature is −37.2 °C on 28 December 2002", kaynak MGM). Yayın günü 24. yıl dönümü.
#   Ad: TDV İslâm Ansiklopedisi "Erzurum" (ilk bilinen adı Theodosiopolis; Türkler 1048-49'dan sonra şehre Erzen dedi,
#   Siirt'teki Erzen'den ayırmak için "Rûm" eklendi; Selçuklu sikkelerinde "Erzenü'r-Rûm"; sonra "Arz-ı Rûm" → Erzurum).
#   Wikipedia başka bir açıklama da veriyor (yakındaki Artze/Erzen halkının göçü), o yüzden "bir görüşe göre".
SELALE = 'File:Erzurum tortum şelalesi.jpg'
SELALE2 = 'File:Tortum Waterfall 2.jpg'
GOL = 'File:Tortum Gölü Erzurum.jpg'
GOL_KIS = 'File:Tortum Lake Feb.JPG'
GOL_DELTA = 'File:Şubat Ayında Tortum Gölü ve Karlı Dağlar.jpg'
VADI = 'File:Tortumtal 02 08 1991 Tortum-See.jpg'
CIFTE = 'File:Erzurum 12 06 1990 Çifte Minare mit Palandöken Dağları.jpg'
CIFTE_KAPI = 'File:Erzurum, Çifte Minare Medresesi (13. Jhdt.) (40381779271).jpg'
KALE = 'File:ارگ ارزروم.jpg'
KUMBET = 'File:Erzurum, sito delle tre tombe (üç kümbetler) 04.jpg'
TESBIH = 'File:Taşhan - Rüstem Paşa Caravanserai 02.jpg'
YUZUK = 'File:Jewelry in Taşhan 02.jpg'
DUKKAN = 'File:Jewelry shops in Taşhan 02.jpg'
NARMAN = 'File:Erzurum-Narman Fairy Chimneys 01.jpg'
PERI = 'File:Land of the Red Fairies.jpg'
PERI2 = 'File:Narman Peri Bacaları 1.jpg'
NARMAN_KIS = 'File:Narman.jpg'
GAR = 'File:TCDD Erzurum Gar Binası.jpg'
KAMPUS = 'File:Atatürk Üniversitesi, 2012.jpg'
PALAN = 'File:Palandöken Mt, Erzurum 01.JPG'

BOLUM = dict(
    kimlik='il25_erzurum',
    zaman='2026-12-28 12:00',
    baslik='25 Erzurum: Heyelanın yarattığı şelale',
    bicim='belgesel',
    ses='Puck',
    hiz=1.08,
    stil='',
    plaka='25',
    il='Erzurum',
    renk='#60A5FA',
    sonraki=('26', 'Eskişehir'),
    vuruslar=[
        Vurus('Türkiye’nin en büyük şelalelerinden birini bir heyelan yarattı. Nasıl mı? Cevabı videonun sonunda.',
              kanca=['BİR HEYELAN', '*ŞELALE YARATTI*'],
              gorsel=[Foto(SELALE, odak=(0.5, 0.33), zoom=(1.0, 1.12)),
                      Foto(GOL, odak=(0.5, 0.4), zoom=(1.0, 1.12), kel='Nasıl')]),
        Vurus('Plaka yirmi beş: Erzurum. İşte bilmediğin beş şey.',
              harita=True,
              gorsel=[Foto(CIFTE, odak=(0.5, 0.6), zoom=(1.0, 1.1), kel='İşte')]),
        Vurus('Bir. Oltu taşı ocaktan çıkınca yumuşacık, havaya değince sertleşiyor. '
              'İşlenene kadar suda saklanıyor.',
              baslik='Havada sertleşen taş',
              gorsel=[Konum('Oltu', 40.5417, 41.9975),
                      Foto(YUZUK, odak=(0.5, 0.5), zoom=(1.0, 1.14), kel='havaya'),
                      Foto(TESBIH, odak=(0.5, 0.35), zoom=(1.0, 1.12), kel='İşlenene'),
                      Foto(DUKKAN, odak=(0.5, 0.55), zoom=(1.0, 1.1), kel='suda')]),
        Vurus('İki. Narman’da kırmızı peri bacaları var. Bu rengi kayalardaki demirden alıyorlar.',
              baslik='Kırmızı peri bacaları',
              gorsel=[Foto(NARMAN, odak=(0.5, 0.45), zoom=(1.0, 1.12)),
                      Foto(PERI, odak=(0.55, 0.35), zoom=(1.0, 1.14), kel='peri'),
                      Foto(PERI2, odak=(0.55, 0.45), zoom=(1.0, 1.12), kel='rengi')],
              sayi=Sayi(62, 'kilometrelik üç vadi', kel='bacaları', sonek=' km')),
        Vurus('Üç. Yirmi dört yıl önce bugün Erzurum’da termometre eksi otuz yedi virgül iki dereceye indi. '
              'Bu, şehrin soğuk rekoru!',
              baslik='Rekor soğuk',
              gorsel=[Konum('Erzurum', 39.9043, 41.2679),
                      Foto(GAR, odak=(0.5, 0.45), zoom=(1.0, 1.12), kel='termometre'),
                      Foto(KAMPUS, odak=(0.3, 0.45), zoom=(1.0, 1.12), kel='virgül'),
                      Foto(GOL_KIS, odak=(0.5, 0.35), zoom=(1.0, 1.12), kel='şehrin')],
              sayi=Sayi(yazi='-37,2 °C', etiket='28 Aralık 2002', kel='eksi')),
        Vurus('Ama asıl sürpriz sonda. Dört. Erzurum’un eski adı Theodosiopolis’ti. Türkler ona Erzen dedi. '
              'Bir görüşe göre Siirt’teki Erzen’le karışmasın diye sonuna Rum eklendi.',
              baslik='Adın sırrı',
              gorsel=[Foto(KUMBET, odak=(0.3, 0.45), zoom=(1.0, 1.12)),
                      Foto(KALE, odak=(0.65, 0.5), zoom=(1.0, 1.12), kel='Erzurum’un'),
                      Foto(CIFTE_KAPI, odak=(0.5, 0.35), zoom=(1.0, 1.12), kel='Türkler'),
                      Foto(CIFTE, odak=(0.5, 0.7), zoom=(1.15, 1.25), kel='Siirt’teki')],
              sayi=Sayi(yazi='ERZEN + RUM', etiket='Selçuklu sikkelerinde: Erzenü’r-Rum', kel='sonuna')),
        Vurus('Ve beş. Bir heyelan Tortum Vadisi’ni kapattı, Tortum Gölü doğdu. '
              'Taşan su yeni bir yol buldu ve kırk sekiz metreden dökülen Tortum Şelalesi oluştu!',
              baslik='Heyelandan doğan şelale',
              gorsel=[Foto(VADI, odak=(0.4, 0.45), zoom=(1.0, 1.12)),
                      Foto(GOL, odak=(0.5, 0.65), zoom=(1.1, 1.2), kel='Gölü'),
                      Foto(GOL_DELTA, odak=(0.55, 0.5), zoom=(1.0, 1.12), kel='Taşan'),
                      Foto(SELALE2, odak=(0.45, 0.35), zoom=(1.0, 1.12), kel='kırk'),
                      Foto(SELALE, odak=(0.45, 0.3), zoom=(1.15, 1.28), kel='Şelalesi')],
              sayi=Sayi(48, 'metreden dökülüyor', kel='kırk', sonek=' m')),
        Vurus('Erzurumlu bir arkadaşına gönder, bakalım biliyor mu? Yarın plaka yirmi altı: Eskişehir.',
              kapanis=True,
              gorsel=[Foto(NARMAN_KIS, odak=(0.6, 0.5), zoom=(1.0, 1.1))]),
    ],
    aciklama='''Türkiye’nin en büyük şelalelerinden birini bir heyelan yarattı! 🌊 Plaka 25: Erzurum!

1️⃣ Oltu taşı (bir tür jet, “siyah kehribar”), ocaktan çıkarıldığında çok yumuşak; havayla temas edince sertleşiyor. Bu yüzden işlenene kadar toprak altında ya da suda saklanıyor. Tespih ve takı yapımında kullanılıyor, 2012’den beri coğrafi işaretli.
2️⃣ Narman Peri Bacaları “kırmızı periler diyarı” olarak biliniyor. Kapadokya’dakilerin aksine tortul kayaçların aşınmasıyla oluştu; kırmızı rengini kayalardaki demirin oksitlenmesinden alıyor. Toplam 62 km uzunluğunda üç vadiden oluşuyor ve 2019’dan beri doğal sit alanı.
3️⃣ 28 Aralık 2002’de Erzurum’da termometre -37,2 °C’ye indi. Bu, Meteoroloji’nin 1929’dan beri ölçtüğü en düşük sıcaklık. Bugün tam 24. yıl dönümü! 🥶
4️⃣ Erzurum’un bilinen ilk adı Theodosiopolis. TDV İslâm Ansiklopedisi’ne göre Türkler şehre Erzen dedi ve Siirt’teki Erzen’den ayırmak için “Rum” ekledi. Selçuklu sikkelerinde “Erzenü’r-Rum” yazıyor; ad zamanla Erz-i Rum, Arz-ı Rum ve Erzurum oldu.
5️⃣ Bir heyelan Tortum Çayı’nın vadisini kapattı ve Tortum Gölü oluştu. Gölün taşan suyu kendine yeni bir yol buldu; böylece 48 m yükseklikten dökülen Tortum Şelalesi doğdu. Suyu 1960’tan beri hidroelektrik santralde de kullanıldığı için şelale en gür hâlini ilkbaharda, mayıs–haziran aylarında alıyor.

Erzurumlu bir arkadaşına gönder 📤
Yarın: Plaka 26 Eskişehir. Takip et: @hertelden.60snbilgi''',
    etiketler=['#erzurum', '#tortumşelalesi', '#plakaplakatürkiye', '#türkiye', '#hertelden'],
    ilk_yorum='Tortum Şelalesi’ni gördün mü? Erzurum’da en sevdiğin yer neresi?',
)
