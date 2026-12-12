from belgesel import *

# Fotoğraflar: Wikimedia Commons (lisans ve yazar açıklamaya otomatik eklenir)
KANCA = 'File:Bingol, Solhan, The Floating Islands.jpg'
SEHIR = 'File:Bingöl Countryside near Bingöl 2006 0788.jpg'
SEHIR2 = 'File:Bingöl Countryside near Bingöl 2006 0785.jpg'
DERE = 'File:Bingöl Countryside near Bingöl 2006 0844.jpg'
YOL = 'File:Bingöl 11.JPG'
ARI = 'File:Western honey bee on a honeycomb.jpg'
PETEK = 'File:Apis mellifera carnica worker honeycomb 3.jpg'
PETEK2 = 'File:Honey comb with capped honey.jpg'
OVA = 'File:Bingöl Airport and Nearby Landscape.jpg'
SULBUS = "File:Sülbüs Dağı'nın Dersim-Cıvrak mevkiinden görünümü 2013-11-30 20-50.JPG"
DAGLAR = 'File:Çele dağının Sülbüs Dağı ndan görünümü 2013-12-03 19-55.JPG'
GOL = 'File:Gülbahar baraj gölü bingöl.jpg'
GOL2 = 'File:Gülbahar barajı - Bingöl.jpg'
ADALAR = 'File:Solhan, The Floating Islands.jpg'
AGAC = 'File:The Floating Islands tree.jpg'
ADA_YAKIN = 'File:The Floating Islands, 50 m deep crater lake.jpg'

BOLUM = dict(
    kimlik='il12_bingol',
    zaman='2026-12-15 18:00',
    baslik='12 Bingöl: Adaları yüzen göl',
    bicim='belgesel',
    ses='Puck',
    hiz=1.08,
    stil='',
    plaka='12',
    il='Bingöl',
    renk='#6BD49A',
    sonraki=('13', 'Bitlis'),
    vuruslar=[
        Vurus('Bingöl’de bir gölün adaları yüzüyor. Nasıl mı? Cevabı videonun sonunda.',
              kanca=['BU ADALAR', '*YÜZÜYOR!*'],
              gorsel=[Foto(KANCA, odak=(0.55, 0.74), zoom=(1.18, 1.28))]),
        Vurus('Plaka on iki: Bingöl. İşte bilmediğin beş şey.',
              harita=True,
              gorsel=[Foto(SEHIR, odak=(0.55, 0.45), zoom=(1.0, 1.1), kel='İşte')]),
        Vurus('Bir. Şehrin eski adı Çapakçur. Rivayete göre bu adı, suyundan içen Büyük İskender koydu. '
              'Bingöl adı bin dokuz yüz kırk beşte geldi.',
              baslik='Eski adı Çapakçur',
              gorsel=[Foto(SEHIR2, odak=(0.6, 0.5), zoom=(1.0, 1.12)),
                      Foto(DERE, odak=(0.45, 0.65), kel='suyundan'),
                      Foto(YOL, odak=(0.5, 0.45), kel='Bingöl')],
              sayi=Sayi(yazi='1945', etiket='“Bingöl” adı', kel='bin dokuz')),
        Vurus('İki. Bingöl balı, Avrupa Birliği’nde coğrafi işaret alan ilk Türk balı. '
              'Tescil, iki bin yirmi dörtte geldi.',
              baslik='Avrupa tescilli bal',
              gorsel=[Foto(ARI, odak=(0.52, 0.4), zoom=(1.0, 1.15)),
                      Foto(PETEK, odak=(0.5, 0.5), kel='Avrupa'),
                      Foto(PETEK2, odak=(0.5, 0.5), zoom=(1.0, 1.12), kel='Tescil')],
              sayi=Sayi(yazi='2024', etiket='AB coğrafi işaret tescili', kel='iki bin')),
        Vurus('Üç. Kuzey Anadolu ve Doğu Anadolu fayları, Karlıova yakınında buluşuyor. '
              'Bilim insanları buraya üçlü eklem diyor.',
              baslik='Fayların buluştuğu yer',
              gorsel=[Foto(OVA, odak=(0.5, 0.5), zoom=(1.0, 1.15)),
                      Konum('Karlıova', 39.2947, 41.0089, kel='Karlıova'),
                      Foto(SULBUS, odak=(0.55, 0.45), kel='Bilim')],
              sayi=Sayi(3, 'fay zonu tek noktada', kel='üçlü')),
        Vurus('Ama asıl sürpriz sonda. Dört. Adını aldığı Bingöl Dağları’nda yetmiş iki kalıcı göl var. '
              'Rivayete göre bir asker bunları görünce: Bu bir değil, bin göl, dedi.',
              baslik='Bir değil, bin göl',
              gorsel=[Foto(DAGLAR, odak=(0.5, 0.45), zoom=(1.0, 1.12)),
                      Foto(GOL, odak=(0.45, 0.55), kel='yetmiş'),
                      Foto(SULBUS, odak=(0.62, 0.35), zoom=(1.2, 1.32), kel='Rivayete'),
                      Foto(GOL2, odak=(0.45, 0.5), zoom=(1.0, 1.1), kel='Bu bir')],
              sayi=Sayi(72, 'kalıcı göl', kel='yetmiş')),
        Vurus('Ve beş. Solhan’daki küçük bir gölde üç ada yüzüyor. '
              'Ölü sazlar ve kökler yüzyıllarca birikip sal gibi bir zemin oluşturmuş. Adalar rüzgârla yer değiştiriyor.',
              baslik='Yüzen adalar',
              gorsel=[Konum('Solhan', 38.9667, 41.0500),
                      Foto(ADALAR, odak=(0.5, 0.55), zoom=(1.0, 1.12), kel='üç'),
                      Foto(ADA_YAKIN, odak=(0.5, 0.5), kel='Ölü'),
                      Foto(AGAC, odak=(0.55, 0.5), kel='Adalar')],
              sayi=Sayi(yazi='3 ADA', etiket='rüzgârla yer değiştiriyor', kel='üç')),
        Vurus('Bingöllü bir arkadaşına gönder, bakalım biliyor mu? Yarın plaka on üç: Bitlis.',
              kapanis=True,
              gorsel=[Foto(KANCA, odak=(0.5, 0.6), zoom=(1.05, 1.15))]),
    ],
    aciklama='''Bingöl’de bir gölün adaları yüzüyor! 🏝️ Plaka 12: Bingöl!

1️⃣ Şehrin eski adı Çapakçur’du. Rivayete göre bu adı, buranın suyundan içen Büyük İskender koydu. İl 1936’da kuruldu; şehir merkezi “Bingöl” adını 1945’te aldı.
2️⃣ Bingöl balı, 10 Temmuz 2024’te Avrupa Birliği’nde coğrafi işaretle tescil edildi: AB tescili alan ilk Türk balı, Türkiye’nin AB’de tescilli 23. ürünü.
3️⃣ Kuzey Anadolu ve Doğu Anadolu fay zonları (Varto fay zonuyla birlikte) Karlıova’nın yaklaşık 10 km kuzeydoğusunda buluşuyor. Bu noktaya “Karlıova üçlü eklemi” deniyor.
4️⃣ Şehir adını Bingöl Dağları’ndan alıyor: 1/25.000 ölçekli haritalarda bu dağlarda 72 kalıcı göl görünüyor. Rivayete göre su arayan bir asker gölleri görünce “Bu bir değil, bin göl” dedi.
5️⃣ Solhan’daki Yüzen Adalar Tabiat Anıtı’nda 3 küçük ada göl üstünde yüzüyor. Ölü sazlar ve bitki kökleri yüzyıllarca birikerek sal gibi bir zemin oluşturmuş; adalar rüzgârla yavaşça yer değiştiriyor.

Bingöllü bir arkadaşına gönder, bakalım biliyor mu? 📤
Yarın: Plaka 13 Bitlis. Takip et: @hertelden.60snbilgi''',
    etiketler=['#bingöl', '#yüzenadalar', '#plakaplakatürkiye', '#türkiye', '#hertelden'],
    ilk_yorum='Bingöl’ün Yüzen Adaları’nı gören var mı? Bingöl’de en sevdiğin yer neresi?',
)
