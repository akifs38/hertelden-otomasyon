from belgesel import *

# Fotoğraflar: Wikimedia Commons (lisans ve yazar açıklamaya otomatik eklenir)
# Kaynaklar: Cennet-Cehennem: KTB "Caves of İçel" (ktb.gov.tr/EN-99377; Cehennem "75 meters east of Cennet Pit"; Cennet'in
#   batı ucunda "ruins of a Byzantium church"); showcaves.com "Cennet ve Cehennem Çökükleri" ("75 m northeast of Cennet";
#   "a 5th century Virgin Mary cave church"); Wikipedia "Cennet and Cehennem" (Cennet ort. 70 m, Cehennem 128 m derin;
#   Cehennem'in kenarı içbükey olduğu için dibine erişim yok; "Zeus kept Typhon temporarily in Cehennem before imprisoning
#   him under Mount Etna" → seste "rivayete göre"); Gazete Vatan 04.08.2026 ve TGRT 08.11.2024 (Vali Pehlivan: 452 basamak;
#   Cehennem'e iniş yok, seyir terasından izleniyor).
#   Kleopatra: worldhistory.org "Cleopatra & Antony" (MÖ 41, Antonius Kleopatra'yı Tarsus'a çağırdı, Kydnos'tan süslü
#   gemiyle geldiği anlatılır); Wikipedia "Cleopatra's Gate" (Tarsus liman kapısı; geç Osmanlı'da "Kancık Kapı", 20. yüzyıl
#   başında "Kleopatra Kapısı" adını aldı; taş ve harç analizine göre Orta Çağ'da yeniden yapıldı). Aziz Pavlus'un Tarsus'ta
#   doğduğu: Elçilerin İşleri 22:3.
#   Kızkalesi: Küre Ansiklopedi "Mersin Kız Kalesi" (kıyı açığında adada; Bizans/Ermeni Kilikya dönemi; kral, kızını yılan
#   sokmasıyla öleceği kehanetinden korumak için denizde kale yaptırdı, yılan üzüm sepetinde geldi → "rivayete göre");
#   CNN Türk 12.07.2019. Uzaklık kaynaklarda 150-600 m arası değiştiği için sayı verilmedi.
#   Limon / muz: Mersin İl Tarım ve Orman Müdürlüğü "2024 Yılı Brifing" (TÜİK 2024: limon Türkiye 1.730.000 t, Mersin
#   835.657 t, %48, 1. sıra; muz Türkiye 875.000 t, Mersin 401.467 t, %46); AA/NTV 21.10.2024 (Vali: muzun yaklaşık yarısı
#   Mersin'de); TÜRKPATENT coğrafi işaret no 56 "Anamur Muzu" (02.06.2002'den geçerli).
#   Barbarossa: Wikipedia "Frederick Barbarossa Memorial (Silifke)" ("he drowned on 10 June 1190 in the Saleph River";
#   Üçüncü Haçlı Seferi; anıt Silifke-Mut yolunda, 36.3957 K, 33.8434 D; ilk yazıt 1971, Federal Almanya Büyükelçiliği);
#   Wikipedia "Göksu" ("known in the Middle Ages as the Saleph"; boğulmanın nasıl olduğu konusunda çelişkili anlatımlar).
# Muz fotoğrafları Anamur'da çekildi. Kleopatra ve Antonius resimleri kamu malı tablolar (de Vos "Tarsos'ta", Alma-Tadema).
CENNET_IC = 'File:Cennet-Cehenem, Mersin, Turkey - Panorama from inside the cave.jpg'
CENNET_DIS = 'File:Cennet-Cehenem, Mersin, Turkey - Outside the cave.jpg'
CEHENNEM = 'File:Cehennem çukuru.jpg'
CEHENNEM2 = 'File:Cehennem çukuru (2).jpg'
LIMAN = 'File:Mersin harbor.jpg'
DEVOS = 'File:Cornelis de Vos - Cleopatra before Marcus Antonius in Tarsos.jpg'
KAPI = 'File:Tarsus, Cilicia, Turkey (23777155148).jpg'
KAPI2 = 'File:Tarsus Cleopatra gate in 2013 9781.jpg'
KIZ_YAKIN = 'File:Korykos - Kızkalesi.jpg'
KIZ_PALMIYE = 'File:Kızkalesi (Maiden\'s castle).jpg'
MUZ_DAL = 'File:Anamur Banana cultivation 5248.jpg'
MUZ_SERA = 'File:Anamur Banana cultivation 7360.jpg'
MUZ_ANIT = 'File:Anamur Roundabout with banana sculpture 7209.jpg'
GOKSU_VADI = 'File:Göksu River.JPG'
ANIT = 'File:Gedenkstein Barbarossa Göksu01.jpg'
KAPANIS = 'File:Toroslar, 33790 Kızkalesi-Erdemli-Mersin, Turkey - panoramio.jpg'

BOLUM = dict(
    kimlik='il33_mersin',
    zaman='2027-01-05 12:00',
    baslik='33 Mersin: Cennetle cehennem arasında yalnızca 75 metre!',
    bicim='belgesel',
    ses='Puck',
    hiz=1.08,
    stil='',
    plaka='33',
    il='Mersin',
    renk='#22D3EE',
    sonraki=('34', 'İstanbul'),
    vuruslar=[
        Vurus('Cennetle cehennem arasında yalnızca yetmiş beş metre var! Cevabı videonun sonunda.',
              kanca=['CENNETLE CEHENNEM', '*75 METRE!*'], kanca_y=640,
              gorsel=[Foto(CENNET_IC, odak=(0.47, 0.45), zoom=(1.0, 1.08)),
                      Foto(CEHENNEM, odak=(0.5, 0.42), zoom=(1.0, 1.08), kel='yetmiş')]),
        Vurus('Plaka otuz üç: Mersin. İşte bilmediğin beş şey.',
              harita=True,
              gorsel=[Foto(LIMAN, odak=(0.35, 0.6), zoom=(1.0, 1.1), kel='İşte')]),
        Vurus('Bir. Kleopatra ile Antonius, Tarsus’ta buluştu. '
              'Ama Kleopatra Kapısı bu adı ancak yirminci yüzyılda aldı.',
              baslik='Kleopatra’nın kapısı mı?',
              gorsel=[Foto(DEVOS, odak=(0.4, 0.5), zoom=(1.0, 1.1)),
                      Konum('Tarsus', 36.9156, 34.8900, kel='Tarsus’ta'),
                      Foto(KAPI, odak=(0.5, 0.55), zoom=(1.0, 1.1), kel='Kapısı'),
                      Foto(KAPI2, odak=(0.5, 0.55), zoom=(1.05, 1.15), kel='yirminci')],
              sayi=Sayi(yazi='20. YÜZYIL', etiket='kapıya Kleopatra’nın adı verildi', kel='Kapısı')),
        Vurus('İki. Kızkalesi denizin içinde, bir adada. '
              'Rivayete göre bir kral, kızını yılandan korumak için yaptırdı.',
              baslik='Denizdeki kale',
              gorsel=[Foto(KIZ_YAKIN, odak=(0.5, 0.5), zoom=(1.0, 1.1)),
                      Konum('Kızkalesi', 36.4567, 34.1475, kel='Rivayete'),
                      Foto(KIZ_PALMIYE, odak=(0.45, 0.42), zoom=(1.0, 1.1), kel='kızını')]),
        Vurus('Üç. Türkiye’deki muzun da limonun da neredeyse yarısı Mersin’den çıkıyor.',
              baslik='Muzun ve limonun yarısı',
              gorsel=[Foto(MUZ_DAL, odak=(0.5, 0.55), zoom=(1.0, 1.1)),
                      Foto(MUZ_SERA, odak=(0.5, 0.5), zoom=(1.0, 1.1), kel='limonun'),
                      Foto(MUZ_ANIT, odak=(0.5, 0.4), zoom=(1.0, 1.1), kel='Mersin’den')],
              sayi=Sayi(46, 'Türkiye muzu · limonda %48', kel='yarısı', onek='%')),
        Vurus('Ama asıl sürpriz sonda. Dört. Haçlı Seferi’ndeki Alman imparatoru Barbarossa, '
              'Göksu Nehri’nde boğuldu.',
              baslik='Nehirde biten sefer',
              gorsel=[Foto(GOKSU_VADI, odak=(0.5, 0.5), zoom=(1.0, 1.1)),
                      Konum('Göksu Nehri', 36.3957, 33.8434, kel='Haçlı'),
                      Foto(ANIT, odak=(0.5, 0.45), zoom=(1.0, 1.1), kel='Barbarossa')],
              sayi=Sayi(yazi='1190', etiket='imparator Göksu’da boğuldu', kel='Barbarossa')),
        Vurus('Ve beş. Cevap: Silifke! Cennet Obruğu’na merdivenle iniliyor, dibinde bin beş yüz yıllık kilise var. '
              'Yetmiş beş metre ötedeki Cehennem’e ise inilmiyor. '
              'Rivayete göre Zeus, canavar Tifon’u burada hapsetti.',
              baslik='Cennet ve Cehennem',
              gorsel=[Foto(CENNET_DIS, odak=(0.78, 0.45), zoom=(1.0, 1.1)),
                      Foto(CENNET_IC, odak=(0.47, 0.45), zoom=(1.05, 1.15), kel='dibinde'),
                      Foto(CEHENNEM2, odak=(0.5, 0.5), zoom=(1.0, 1.1), kel='Yetmiş'),
                      Foto(CEHENNEM, odak=(0.5, 0.45), zoom=(1.05, 1.15), kel='Rivayete')],
              sayi=Sayi(75, 'metre: Cennet’ten Cehennem’e', kel='Yetmiş', sonek=' m')),
        Vurus('Mersinli bir arkadaşına gönder, bakalım biliyor mu? Yarın plaka otuz dört: İstanbul.',
              kapanis=True,
              gorsel=[Foto(KAPANIS, odak=(0.6, 0.35), zoom=(1.0, 1.1))]),
    ],
    aciklama='''Cennetle cehennem arasında yalnızca 75 metre var! 😱 Plaka 33: Mersin!

1️⃣ Kleopatra ile Marcus Antonius MÖ 41’de Tarsus’ta buluştu; Kleopatra’nın Kydnos (Berdan) Çayı’ndan süslü bir gemiyle geldiği anlatılır. Tarsus’taki “Kleopatra Kapısı” ise bu adı 20. yüzyılın başında aldı: geç Osmanlı döneminde “Kancık Kapı” diye biliniyordu ve bugünkü hâlini Orta Çağ’da almış. Aziz Pavlus da Tarsus’ta doğdu.
2️⃣ Kızkalesi, Erdemli’de kıyının hemen açığındaki küçük bir adaya kurulmuş bir Orta Çağ kalesi; karşısında karadaki Korykos Kalesi duruyor. Rivayete göre bir kral, kızının yılan sokmasıyla öleceği kehanetini duyunca onu bu adaya yerleştirdi; ama yılan bir üzüm sepetinin içinde geldi. 🏰
3️⃣ TÜİK 2024 verilerine göre Türkiye’de üretilen muzun %46’sı (401 bin ton) ve limonun %48’i (836 bin ton) Mersin’den çıkıyor. Anamur Muzu 2002’den beri coğrafi işaretli. 🍌🍋
4️⃣ Üçüncü Haçlı Seferi’ne çıkan Kutsal Roma-Germen İmparatoru I. Friedrich Barbarossa, 10 Haziran 1190’da Silifke yakınlarında Göksu Nehri’nde (Orta Çağ’daki adıyla Saleph) boğuldu. Nasıl boğulduğu kaynaklarda farklı anlatılır. Silifke–Mut yolunda onun anısına bir anıt var.
5️⃣ Cevap: Silifke’deki Cennet ve Cehennem obrukları! Cennet Obruğu’nun dibine merdivenle iniliyor; dipteki mağaranın ağzında 5. yüzyıldan kalma bir Meryem Ana kilisesi var. Yaklaşık 75 m ötedeki Cehennem Obruğu’nun kenarları içe doğru eğimli olduğu için içine inilmiyor, seyir terasından bakılıyor. Rivayete göre Zeus, canavar Tifon’u (Typhon) Etna Yanardağı’nın altına kapatmadan önce burada hapsetti. 🕳️

Mersinli bir arkadaşına gönder 📤
Yarın: Plaka 34 İstanbul. Takip et: @hertelden.60snbilgi''',
    etiketler=['#mersin', '#cennetcehennem', '#plakaplakatürkiye', '#türkiye', '#hertelden'],
    ilk_yorum='Mersin denince aklına ilk ne geliyor? Kızkalesi mi, tantuni mi, limon mu?',
)
