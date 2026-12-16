from belgesel import *

# Fotoğraflar: Wikimedia Commons (lisans ve yazar açıklamaya otomatik eklenir)
# YAREN: kare geniş; odak leylekte olduğu için dikey kırpmada yalnızca leylek ve kayığın burnu görünür (kişi görünmez).
YAREN = 'File:Adem Amca ve Yaren Leylek 2020.jpg'
SEHIR = 'File:Koza Han, Bursa1.jpg'
ISKENDER1 = 'File:İskender Kebap.jpg'
ISKENDER2 = 'File:Iskender Kebap Bursa Iskender.JPG'
ISKENDER3 = 'File:İskender kebap.JPG'
ULU_DIS = 'File:71 Bursa la Grande Moschea (Edited).jpg'
ULU_IC = 'File:Grand Mosque of Bursa 02.jpg'
ULU_KUBBE = 'File:Bursa Ulu Cami General view 9805.jpg'
ULUDAG1 = 'File:Uludağ - Olympos Misios.jpg'
ULUDAG2 = 'File:Uludağ Road.jpg'
ULUDAG3 = 'File:Uludağ,2018.jpg'
IZNIK = 'File:İznik.jpg'
IZNIK_HAVA = 'File:Aerial view of Lake İznik from north-east (IMG 2266).jpg'
IZNIK_YANSIMA = 'File:Lake İznik reflections.jpg'
IZNIK_SAHIL = 'File:Sahildeniznik.jpg'
LEYLEK = 'File:White stork (44754931881).jpg'
KAYIKLAR = 'File:Quadruplum.jpg'
KAPANIS = 'File:Cumalıkızık, Bursa 6.jpg'

BOLUM = dict(
    kimlik='il16_bursa',
    zaman='2026-12-19 18:00',
    baslik='16 Bursa: Bu leylek neden 15 yıldır aynı kayığa konuyor?',
    bicim='belgesel',
    ses='Puck',
    hiz=1.08,
    stil='',
    plaka='16',
    il='Bursa',
    renk='#C6F135',
    sonraki=('17', 'Çanakkale'),
    vuruslar=[
        Vurus('Bu leylek neden on beş yıldır aynı kayığa konuyor? Cevabı videonun sonunda.',
              kanca=['15 YILDIR', '*AYNI KAYIKTA!*'], kanca_y=1290,
              gorsel=[Foto(YAREN, odak=(0.85, 0.42), zoom=(1.0, 1.08))]),
        Vurus('Plaka on altı: Bursa. İşte bilmediğin beş şey.',
              harita=True,
              gorsel=[Foto(SEHIR, odak=(0.46, 0.5), zoom=(1.0, 1.1), kel='İşte')]),
        Vurus('Bir. İskender kebabın adı, bin sekiz yüz altmış yedide Bursa’da dükkân açan İskender Efendi’den geliyor.',
              baslik='Büyük İskender değil',
              gorsel=[Foto(ISKENDER1, odak=(0.5, 0.5), zoom=(1.0, 1.12)),
                      Foto(ISKENDER2, odak=(0.45, 0.5), zoom=(1.0, 1.1), kel='bin sekiz'),
                      Foto(ISKENDER3, odak=(0.5, 0.5), zoom=(1.0, 1.12), kel='dükkân')],
              sayi=Sayi(yazi='1867', etiket='Kayhan Çarşısı, Bursa', kel='bin sekiz')),
        Vurus('İki. Rivayete göre Yıldırım Bayezid, yirmi cami yaptırmak istedi. '
              'Sonunda tek cami yapıldı, ama yirmi kubbeli: Ulu Cami.',
              baslik='20 cami yerine 20 kubbe',
              gorsel=[Foto(ULU_DIS, odak=(0.43, 0.5), zoom=(1.0, 1.1)),
                      Foto(ULU_IC, odak=(0.5, 0.5), zoom=(1.0, 1.1), kel='yirmi cami'),
                      Foto(ULU_KUBBE, odak=(0.5, 0.35), zoom=(1.0, 1.12), kel='ama')],
              sayi=Sayi(20, 'kubbeli tek cami', kel='yirmi kubbeli')),
        Vurus('Üç. Uludağ’ın antik çağdaki adı Olimpos’tu. Osmanlı döneminde ise Keşiş Dağı deniyordu.',
              baslik='Bursa’nın Olimpos’u',
              gorsel=[Konum('Uludağ', 40.0706, 29.2214),
                      Foto(ULUDAG1, odak=(0.45, 0.5), zoom=(1.0, 1.12), kel='adı'),
                      Foto(ULUDAG2, odak=(0.35, 0.5), zoom=(1.0, 1.12), kel='Osmanlı'),
                      Foto(ULUDAG3, odak=(0.25, 0.6), zoom=(1.0, 1.12), kel='Keşiş')],
              sayi=Sayi(yazi='OLİMPOS', etiket='Uludağ’ın antik adı', kel='Olimpos')),
        Vurus('Ama asıl sürpriz sonda. Dört. İki bin on dörtte, havadan bakılınca '
              'İznik Gölü’nün altında bin altı yüz yıllık bir kilise görüldü. Göl çekilince kalıntılar ortaya çıktı.',
              baslik='Gölün altındaki kilise',
              gorsel=[Foto(IZNIK, odak=(0.5, 0.5), zoom=(1.0, 1.1)),
                      Foto(IZNIK_HAVA, odak=(0.4, 0.5), zoom=(1.0, 1.12), kel='İki bin'),
                      Konum('İznik Gölü', 40.4300, 29.5300, kel='İznik'),
                      Foto(IZNIK_YANSIMA, odak=(0.6, 0.5), zoom=(1.0, 1.12), kel='bin altı'),
                      Foto(IZNIK_SAHIL, odak=(0.35, 0.5), zoom=(1.0, 1.1), kel='Göl çekilince')],
              sayi=Sayi(yazi='1.600 YIL', etiket='göl altındaki kilise', kel='bin altı')),
        Vurus('Ve beş. Leyleğin adı Yaren. İki bin on birde bir balıkçının kayığına kondu, balıkçı da ona balık verdi. '
              'O günden beri her yıl aynı kayığa dönüyor.',
              baslik='Yaren leylek',
              gorsel=[Foto(LEYLEK, odak=(0.62, 0.45), zoom=(1.0, 1.1)),
                      Foto(KAYIKLAR, odak=(0.4, 0.6), zoom=(1.0, 1.12), kel='İki bin'),
                      Konum('Eskikaraağaç', 40.1864, 28.6125, kel='balıkçı da'),
                      Foto(YAREN, odak=(0.85, 0.42), zoom=(1.02, 1.12), kel='O günden')],
              sayi=Sayi(yazi='2011', etiket='ilk buluşma', kel='İki bin')),
        Vurus('Bursalı bir arkadaşına gönder, bakalım biliyor mu? Yarın plaka on yedi: Çanakkale.',
              kapanis=True,
              gorsel=[Foto(KAPANIS, odak=(0.55, 0.45), zoom=(1.0, 1.1))]),
    ],
    aciklama='''Bu leylek neden 15 yıldır aynı kayığa konuyor? 🛶 Plaka 16: Bursa!

1️⃣ İskender kebabın Büyük İskender’le ilgisi yok. Adı, 1867’de Kayhan Çarşısı’nda dükkân açan İskender Efendi’den geliyor (işletmenin kendi tarihçesine göre).
2️⃣ Rivayete göre Yıldırım Bayezid, Niğbolu Zaferi’nden sonra 20 cami yaptırmak istedi; Emir Sultan’ın önerisiyle 20 kubbeli tek cami yapıldı: Ulu Cami (1396-1400).
3️⃣ Uludağ (2.543 m), antik çağda Misya Olimposu diye biliniyordu. Osmanlı döneminde adı Keşiş Dağı’ydı; Uludağ adı cumhuriyet yıllarında verildi.
4️⃣ 2014’te havadan çekilen fotoğraflarda İznik Gölü’nün altında yaklaşık 1.600 yıllık bir bazilika görüldü. Archaeology dergisi onu yılın en önemli 10 keşfi arasında gösterdi. Göl çekildiği için kalıntılar bugün su üstünde.
5️⃣ Yaren leylek, 2011’de Eskikaraağaç’ta balıkçı Adem Yılmaz’ın kayığına kondu; o da balık verdi. Yaren, 2026 Şubat’ında 15. kez geldi.

Bursalı bir arkadaşına gönder, bakalım biliyor mu? 📤
Yarın: Plaka 17 Çanakkale. Takip et: @hertelden.60snbilgi''',
    etiketler=['#bursa', '#yarenleylek', '#plakaplakatürkiye', '#türkiye', '#hertelden'],
    ilk_yorum='Yaren’in hikâyesini biliyor muydun? Bursa’da en sevdiğin yer neresi?',
)
