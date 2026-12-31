# Uzun, yatay YouTube videosu 1: Hz. Musa ile Hızır (Kehf 60-82). Çizim: reels/dram/hizir.py, motor: reels/dram/yatay.py
# Instagram sırasına GİRMEZ (bolumler/ dışında). Hz. Musa, Hızır ve genç yardımcı hiçbir karede gösterilmez.
# Kaynaklar:
#   Kehf 61-82 (Diyanet meali, Milliyet 30.01.2026 metni; ifadeler kendi cümlelerimizle aktarıldı).
#   Buhârî 122, 3401 (sunnah.com) ve 4725: soru ve cevap, sepetteki balık, kaya ve uyku, geminin ücretsiz alması,
#     serçe, tahtanın sökülmesi, duvarın elle doğrultulması, "keşke Musa sabretseydi".
#   Adın Kur'an'da geçmemesi: TDV İslâm Ansiklopedisi "Hızır". Yerin belirtilmemesi: TDV "Mecmau'l-bahreyn".
#   Çocuk: "hiçbir ilahî din suçsuz bir insanın öldürülmesini onaylamaz": Kur'an Yolu Tefsiri III, 573-574 (sorularlaislamiyet.com
#     aktarımı); yorum farkları: Ömer Çelik tefsiri, Kehf 80 (islamveihsan.com).
#   Samandağ inanışı: Çelepi, Turkish Studies 4/3 (2009), s. 533-549 ("inanışa göre").
BOLUM = dict(
    kimlik='uz01_hizir',
    zaman='2027-01-01 01:00',
    baslik='Hz. Musa ile Hızır: Üç Olayın Sırrı',
    bicim='uzun',
    cizim_modulu='hizir',
    cizim=2,
    ses='Sulafat',
    hiz=1.06,
    stil='Sakin, sıcak ve merak uyandıran bir kıssa anlatıcısı gibi, ağırbaşlı ama akıcı oku:',
    satirlar=[
        # 0 kanca
        'Denizin ortasında bir adam, yolcusu olduğu gemiyi deliyor. Hiçbir şey açıklamıyor. Sonra çok daha ağır bir iş yapıyor. '
        'En sonunda da, ona bir lokma ekmek vermeyen bir şehrin yıkılan duvarını bedavaya onarıyor. Üç olay. Üçü de akla sığmıyor. '
        'Yanındaki yolcu her seferinde itiraz ediyor. O yolcu, Hazreti Musa. Ve üç olayın sırrı, ancak ayrılırken açıklanacak.',
        # 1 başlık
        'Bu kıssa, Kur’an’da Kehf suresinde anlatılır. Bazı ayrıntılar ise hadislerden gelir. Onları ayrıca söyleyeceğiz.',
        # 2 soru
        'Hadise göre her şey bir soruyla başladı. Hazreti Musa, İsrailoğulları’na konuşuyordu. Biri sordu: “İnsanların en bilgilisi kim?” '
        'Musa, “Benim,” dedi. Oysa bunu Allah’a bırakması gerekirdi. Ve kendisine bildirildi: İki denizin birleştiği yerde, '
        'senden daha bilgili bir kul var. Musa’nın artık tek isteği, onu bulmaktı.',
        # 3 balık
        'Verilen işaret tuhaftı: Yanına bir balık al. Balığı nerede kaybedersen, aradığın kişi oradadır. Musa, genç yardımcısıyla yola çıktı. '
        'Kararlıydı: “İki denizin birleştiği yere varmadan durmayacağım. Gerekirse yıllarca yürürüm.”',
        # 4 kaya
        'Bir kayanın yanında mola verdiler. Ve orada, sepetteki balık denize kaydı, sularda bir yol tutup gözden kayboldu. '
        'Genç yardımcı bunu söylemeyi unuttu. Yeniden yola düştüler. Epey yürüdükten sonra Musa, “Yemeğimizi getir, bu yolculuk bizi çok yordu,” dedi. '
        'Genç adam o an hatırladı: “Kayanın yanında balığı unuttum!” Musa’nın cevabı şaşırtıcıydı: “Aradığımız da buydu.” '
        'Kendi ayak izlerini takip ederek geri döndüler.',
        # 5 buluşma
        'Kayanın yanında birini buldular. Kur’an onun adını vermez; kendisine rahmet ve ilim verilmiş bir kul, der. Hadislerdeki adı, Hızır’dır. '
        'Musa nazikçe sordu: “Sana öğretilenlerden bana da öğretmen için, peşinden gelebilir miyim?” Cevap beklediği gibi değildi: '
        '“Sen benimle olmaya sabredemezsin. İç yüzünü bilmediğin bir şeye nasıl sabredeceksin?” Musa söz verdi: “İnşallah beni sabırlı bulacaksın.” '
        'Hızır’ın tek bir şartı vardı: Ben anlatmadan, hiçbir şey sorma.',
        # 6 serçe
        'Kıyıda bir gemiye rastladılar. Hadise göre gemidekiler Hızır’ı tanıdı ve onlardan ücret bile almadı. O sırada bir serçe, '
        'geminin kenarına kondu ve gagasını denize daldırdı. Hızır dedi ki: “Allah’ın ilmi yanında, benim bilgimle senin bilgin, '
        'bu serçenin denizden aldığı kadardır.”',
        # 7 gemi
        'Sonra Hızır, geminin bir tahtasını söküverdi! Hem de onları bedava taşıyan insanların gemisini. Musa dayanamadı: '
        '“İçindekileri boğmak için mi deldin? Çok kötü bir iş yaptın!” Hızır sakindi: “Sen benimle olmaya sabredemezsin, demedim mi?” '
        'Musa verdiği sözü hatırladı: “Unuttum. Beni bağışla.”',
        # 8 çocuk
        'Yola devam ettiler. Ve kıssanın en ağır anına geldiler. Karşılarına bir çocuk çıktı. Hızır, onun hayatına son verdi. Musa sarsıldı: '
        '“Masum bir cana nasıl kıydın? Bu, korkunç bir şey!” Cevap aynıydı: “Sabredemezsin, demedim mi?” Musa bu kez, kendi sınırını kendi koydu: '
        '“Bundan sonra sana bir şey sorarsam, artık benimle yol arkadaşlığı etme.”',
        # 9 duvar
        'Sonunda bir şehre vardılar. Yiyecek istediler. Kimse onları misafir etmedi. Kapılar bir bir kapandı. Ve orada, yıkılmak üzere olan bir duvar gördüler. '
        'Hızır durdu ve duvarı doğrulttu. Karşılığında hiçbir şey istemedi. Musa yine dayanamadı: “İsteseydin, bunun için bir ücret alabilirdin!” '
        'Bu üçüncüydü. Hızır’ın cevabı kısa oldu: “İşte bu, seninle benim ayrılışımız.”',
        # 10 ara soru
        'Burada bir an duralım. Sen olsaydın, ilk hangisinde dayanamazdın? Cevabını aklında tut. Çünkü Hızır, ayrılmadan önce, '
        'gördüklerinin iç yüzünü anlatmaya başladı.',
        # 11 gemi sırrı
        'Önce gemi. O gemi, denizde çalışan yoksul insanlarındı. Ama ileride, gemilere zorla el koyan bir kral vardı. '
        'Hızır gemiyi batırmak değil, kusurlu göstermek istemişti. Kusurlu bir gemi, o kralın işine yaramazdı. '
        'Yoksulların felaket sandığı şey, aslında onları kurtarmıştı. Bir tahta gitti, gemi kaldı.',
        # 12 çocuk sırrı
        'Sonra çocuk. Kur’an’a göre anne babası, inanan insanlardı. Çocuğun, onları azgınlığa ve inkâra sürüklemesinden korkulmuştu. '
        'Rablerinin onlara daha temiz, daha merhametli bir evlat vermesi istenmişti. Müfessirler bu olayı farklı farklı yorumlar. '
        'Kur’an Yolu tefsiri ise şunu hatırlatır: Hiçbir ilahi din, suçsuz bir insanın öldürülmesini onaylamaz. Yani kimse, bu kıssayı kendine gerekçe yapamaz.',
        # 13 duvar sırrı
        'Ve duvar. O duvar, şehirdeki iki yetim çocuğundu. Altında, onlara ait bir hazine vardı. Babaları iyi bir insandı. '
        'Duvar yıkılsaydı, hazine ortaya çıkacaktı. Oysa Rableri istedi ki, çocuklar büyüsün ve hazinelerini kendileri çıkarsın. '
        'Kapılarını kapatan o şehirde, iki yetimin geleceği korunmuştu. Hızır son sözünü söyledi: “Ben bunları kendiliğimden yapmadım.”',
        # 14 anlam
        'Üç olay, üç gizli taraf. Musa’nın gördükleri doğruydu. Gemi gerçekten delinmişti. Ama gördüğü, hikâyenin tamamı değildi. '
        'Bizim de bazen gemimiz delinir. Bir kapı yüzümüze kapanır. Beklediğimiz haber gelmez. Kıssa bize, haksızlığa susmayı öğretmez. '
        'Yalnızca, henüz görmediğimiz bir taraf olabileceğini hatırlatır.',
        # 15 nerede
        'Peki bu buluşma nerede oldu? Kur’an yerini söylemez. Ama Hatay’ın Samandağ ilçesinde, deniz kıyısında bir Hızır türbesi var. '
        'Asi Nehri de denize burada kavuşuyor. Yöredeki inanışa göre, iki yolcu işte orada buluştu. Hadiste, Hazreti Muhammed’in şöyle dediği aktarılır: '
        'Keşke Musa biraz daha sabretseydi de, aralarında geçenleri daha çok dinleseydik.',
        # 16 kapanış
        'Sen olsan gemide mi dayanamazdın, duvarda mı? Yorumlara yaz. Sıradaki hikâyemizde, bir mağarada uyuyup yüzyıllar sonra uyanan gençler var. '
        'Kaçırmamak için abone ol.',
    ],
    bolumler_=[(0, 'Üç akıl almaz olay'), (2, 'En bilgili kim?'), (4, 'Kaybolan balık'), (5, 'Hızır’ın tek şartı'), (7, 'Birinci olay: Gemi'),
               (8, 'İkinci olay: Çocuk'), (9, 'Üçüncü olay: Duvar'), (11, 'Geminin sırrı'), (12, 'Çocuğun sırrı'), (13, 'Duvarın sırrı'),
               (14, 'Kıssa bize ne söylüyor?'), (15, 'Nerede buluştular?')],
    aciklama='''Bir adam, yolcusu olduğu gemiyi deliyor. Sonra çok daha ağır bir şey yapıyor. En sonunda, ona ekmek vermeyen bir şehrin duvarını bedavaya onarıyor. Neden?

Kehf suresinde anlatılan Hz. Musa ile Hızır kıssası: üç olay, üç sır.

{bolumler}

📖 Kaynaklar
• Kur’an, Kehf 60-82 (ifadeler kendi cümlelerimizle aktarılmıştır)
• Buhârî 122, 3401, 4725: soru, serçe, geminin ücretsiz taşıması, “keşke sabretseydi”
• TDV İslâm Ansiklopedisi: “Hızır”, “Mecmau’l-bahreyn”
• Kur’an Yolu Tefsiri, Kehf 79-82
• Hatay’daki inanış: A. Çelepi, “Hatay’da Hızır İnanışları”, Turkish Studies 4/3, 2009

Peygamberler ve Hızır hiçbir karede gösterilmemiştir. Çizimler ve müzik özgündür, kodla üretilmiştir. Seslendirme yapay zekâ ile yapılmıştır. Bir hata görürsen yorumlara yaz, düzeltelim.

💬 Sen olsan ilk hangisinde dayanamazdın?

Instagram: @hertelden.60snbilgi

#kıssa #hızır #hzmusa''',
    youtube=dict(kategori='27', etiketler=['hz musa ile hızır', 'hızır kıssası', 'hz musa hızır kıssası', 'kehf suresi', 'dini hikayeler', 'kıssa', 'dini kıssalar',
                                          'hızır aleyhisselam', 'peygamber kıssaları', 'kuran kıssaları', 'animasyon hikaye']),
)
