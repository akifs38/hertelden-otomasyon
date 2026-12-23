from belgesel import *

# Fotoğraflar: Wikimedia Commons (lisans ve yazar açıklamaya otomatik eklenir)
# Kaynaklar: Ad: Wikipedia "Elazığ" (Mezre, Harput'un altındaki ovada büyüdü; 1866'da Abdülaziz onuruna Mamuretülaziz,
#   halk ağzında Elaziz; 17.11.1937 "El'azık", 10.12.1937 "Elazığ"); KÜRE Ansiklopedi "Elazığ" (1867, 1937 Atatürk ziyareti).
#   Keban: Wikipedia "Keban Dam" (1966–1974, Fırat'taki ilk büyük baraj; göl 675 km², "reputedly" Van, Tuz ve Atatürk Barajı
#   gölünden sonra Türkiye'nin 4. büyük gölü).
#   Buzluk Mağarası: Kültür ve Turizm Bakanlığı "Caves of Elazığ" (Harput'un kuzeydoğusu, Elazığ'a 11 km; buz yazın oluşur,
#   kışın oluşmaz); showcaves.com "Buzluk Mağarası" (yöre halkı haziran–ağustosta buzu çıkarıp Harput'ta satardı;
#   "kışın sıcak mağara" iddiası yanlış, o yüzden kullanılmadı).
#   Eğri minare: TRT Haber 21.6.2018 (Harput Ulu Camii 1156–57, Artuklu Fahreddin Karaaslan; eğim 3,5–7 derece arası ölçülmüş;
#   bilinçli mi eğri yapıldı, depremle mi eğildi tartışmalı); Daily Sabah 31.10.2016 (Prof. Dr. İsmail Aytaç, Fırat Üni.:
#   eğim Pisa'dan fazla). Ölçümler farklı olduğu için "bir ölçüme göre" denildi.
#   Süt Kalesi: Wikipedia "Harput Castle" (Urartu, MÖ 8. yy; "according to legend" su kıtlığı yüzünden harca süt katıldı);
#   KÜRE "Harput Kalesi (Süt Kalesi)" (rivayet). Kudüs Kralı: KÜRE "Belek b. Behram" (18.4.1123'te Kudüs Kralı Baudouin esir,
#   Haçlı liderleri Harput'ta hapsedildi); Wikipedia "Baldwin II of Jerusalem" (Nisan 1123 esir, Harput kalesine götürüldü).
# Not: Hazar Gölü (Dicle'nin kaynağı, Batık Şehir) için Commons'ta uygun boyut ve lisansta fotoğraf bulunamadığı için kullanılmadı.
KALE = 'File:Festung Harput.jpg'
KULE = 'File:Harput 23.jpg'
MERKEZ = 'File:Elazığ City Center.jpg'
YUKARIDAN = 'File:Elazığ 38.jpg'
MANZARA = 'File:Harput Elâzığ view in 2007 9648.jpg'
YOL = 'File:Harput Elâzığ view in 2006 1194.jpg'
BARAJ = 'File:Elazığ Keban Barajı.jpg'
GOL = 'File:The Euphrates River in Turkey in Agın (52032274900).jpg'
BUZ = 'File:Elazığ 99.jpg'
KAYA = 'File:Elazığ 18.jpg'
CAMI = 'File:Harput-Ulucami-Elazığ - panoramio.jpg'
MINARE = 'File:Harput Ulu Camii.jpg'
KAPI = 'File:Harput Kalesi 1055.jpg'
SUR = 'File:Harput 28.jpg'
HAVADAN = 'File:Harput Kalesi 1035.jpg'
IZZETPASA = 'File:Elazig Izzetpascha-Moschee.jpg'

BOLUM = dict(
    kimlik='il23_elazig',
    zaman='2026-12-26 12:00',
    baslik='23 Elazığ: Sütle yapıldığı söylenen kale',
    bicim='belgesel',
    ses='Puck',
    hiz=1.08,
    stil='',
    plaka='23',
    il='Elazığ',
    renk='#FFD166',
    sonraki=('24', 'Erzincan'),
    vuruslar=[
        Vurus('Elazığ’da, harcına su yerine süt katıldığı söylenen bir kale var. Neden süt? Cevabı videonun sonunda.',
              kanca=['SÜTLE YAPILAN', '*KALE Mİ?*'], kanca_y=1330,
              gorsel=[Foto(KALE, odak=(0.42, 0.62), zoom=(1.22, 1.32)),
                      Foto(KULE, odak=(0.5, 0.35), zoom=(1.0, 1.12), kel='Neden')]),
        Vurus('Plaka yirmi üç: Elazığ. İşte bilmediğin beş şey.',
              harita=True,
              gorsel=[Foto(MERKEZ, odak=(0.45, 0.5), zoom=(1.0, 1.1), kel='İşte')]),
        Vurus('Bir. Adı bir padişahtan geliyor: Abdülaziz. Mamuretülaziz, Elaziz derken bin dokuz yüz otuz yedide Elazığ oldu.',
              baslik='Adı bir padişahtan',
              gorsel=[Foto(YUKARIDAN, odak=(0.5, 0.55), zoom=(1.0, 1.12)),
                      Foto(MANZARA, odak=(0.5, 0.65), zoom=(1.0, 1.12), kel='Mamuretülaziz'),
                      Foto(YOL, odak=(0.55, 0.6), zoom=(1.0, 1.12), kel='bin')],
              sayi=Sayi(yazi='1937', etiket='yılında Elazığ oldu', kel='bin')),
        Vurus('İki. Fırat’ın üzerindeki ilk büyük baraj Keban. Baraj gölü, Türkiye’nin dördüncü büyük gölü sayılıyor.',
              baslik='Fırat’ın ilk büyük barajı',
              gorsel=[Konum('Keban Barajı', 38.8070, 38.7550),
                      Foto(BARAJ, odak=(0.65, 0.45), zoom=(1.0, 1.12), kel='baraj'),
                      Foto(GOL, odak=(0.5, 0.4), zoom=(1.0, 1.12), kel='dördüncü')],
              sayi=Sayi(4, 'büyük göl (675 km²)', kel='dördüncü', sonek='.')),
        Vurus('Üç. Buzluk Mağarası’nda buz kışın değil, yazın oluşuyor! Eskiden bu buz çıkarılıp Harput’ta satılırdı.',
              baslik='Yazın buz tutan mağara',
              gorsel=[Konum('Buzluk Mağarası', 38.7359, 39.2835),
                      Foto(BUZ, odak=(0.4, 0.55), zoom=(1.0, 1.12), kel='buz kışın'),
                      Foto(KAYA, odak=(0.45, 0.5), zoom=(1.0, 1.12), kel='Eskiden')]),
        Vurus('Ama asıl sürpriz sonda. Dört. Harput Ulu Camii’nin sekiz yüz yetmiş yıllık minaresi eğri. '
              'Bir ölçüme göre Pisa Kulesi’nden bile eğik!',
              baslik='Pisa’yla yarışan minare',
              gorsel=[Foto(CAMI, odak=(0.6, 0.4), zoom=(1.0, 1.12)),
                      Konum('Harput Ulu Camii', 38.7072, 39.2508, kel='Harput'),
                      Foto(MINARE, odak=(0.5, 0.45), zoom=(1.0, 1.12), kel='minaresi'),
                      Foto(CAMI, odak=(0.62, 0.3), zoom=(1.3, 1.42), kel='Pisa')],
              sayi=Sayi(870, 'yıllık eğri minare', kel='sekiz', sonek=' yıl')),
        Vurus('Ve beş. Harput Kalesi’nin bir adı da Süt Kalesi. Rivayete göre su kıtlığında harca su yerine süt katıldı. '
              'Bu kalede bir Kudüs Kralı bile esir tutuldu!',
              baslik='Süt Kalesi',
              gorsel=[Konum('Harput Kalesi', 38.7034, 39.2574),
                      Foto(KALE, odak=(0.42, 0.5), zoom=(1.0, 1.12), kel='Süt'),
                      Foto(KAPI, odak=(0.5, 0.5), zoom=(1.0, 1.12), kel='Rivayete'),
                      Foto(SUR, odak=(0.5, 0.45), zoom=(1.0, 1.12), kel='harca'),
                      Foto(HAVADAN, odak=(0.45, 0.5), zoom=(1.0, 1.12), kel='Kudüs')],
              sayi=Sayi(yazi='1123', etiket='Kudüs Kralı burada esir', kel='Kudüs')),
        Vurus('Elazığlı bir arkadaşına gönder, bakalım biliyor mu? Yarın plaka yirmi dört: Erzincan.',
              kapanis=True,
              gorsel=[Foto(IZZETPASA, odak=(0.72, 0.5), zoom=(1.0, 1.1))]),
    ],
    aciklama='''Elazığ’da sütle yapıldığı söylenen bir kale var! 🥛 Plaka 23: Elazığ!

1️⃣ Şehrin adı Sultan Abdülaziz’den geliyor. Harput’un eteğindeki ovada büyüyen yeni merkezin adı 1860’larda padişahın onuruna Mamuretülaziz oldu, halk kısaca “Elaziz” dedi. 1937’de Atatürk’ün ziyaretinin ardından ad önce “El’azık”, aynı yıl da Elazığ olarak değiştirildi.
2️⃣ Keban Barajı (1966–1974), Fırat üzerinde yapılan ilk büyük baraj. Yaklaşık 675 km²’lik baraj gölü; Van Gölü, Tuz Gölü ve Atatürk Barajı gölünden sonra Türkiye’nin 4. büyük gölü sayılıyor.
3️⃣ Harput yakınındaki Buzluk Mağarası’nda buz kışın değil, yaz aylarında oluşuyor (Kültür ve Turizm Bakanlığı). Eskiden yöre halkı yazın bu buzu çıkarıp Harput’ta satarmış.
4️⃣ Harput Ulu Camii, Artuklu hükümdarı Fahreddin Karaaslan döneminde 1156–1157’de yapıldı. Yaklaşık 870 yıllık minaresi eğri; Fırat Üniversitesi’nden Prof. Dr. İsmail Aytaç’ın ölçümüne göre eğimi Pisa Kulesi’nden bile fazla. Minarenin baştan mı eğri yapıldığı, yoksa depremlerle mi eğildiği tartışmalı.
5️⃣ Urartular döneminden (MÖ 8. yüzyıl) kalan Harput Kalesi’nin bir adı da Süt Kalesi. Rivayete göre kale yapılırken su kıtlığı vardı ve harca su yerine süt katıldı. Artuklu emiri Belek Gazi, 1123’te esir aldığı Kudüs Kralı II. Baudouin’i bu kalede tuttu.

Elazığlı bir arkadaşına gönder 📤
Yarın: Plaka 24 Erzincan. Takip et: @hertelden.60snbilgi''',
    etiketler=['#elazığ', '#harput', '#plakaplakatürkiye', '#türkiye', '#hertelden'],
    ilk_yorum='Süt Kalesi’ni duymuş muydun? Elazığ’da en sevdiğin yer neresi?',
)
