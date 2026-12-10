from belgesel import *

# Fotoğraflar: Wikimedia Commons (lisans ve yazar açıklamaya otomatik eklenir)
KANCA = 'File:Erdek Gulf-IMG 20250921 173046~3.jpg'
SAAT = 'File:Balıkesir Clock Tower front view, Balıkesir, 2023.jpg'
PELIKAN = 'File:Manyas Kuş Cenneti.jpg'
KUS_GOLU = 'File:Manyas Bird Sanctuary (23042018).jpg'
ULEKSIT = 'File:Ulexite Boron Minéraux SU.jpg'
KOLEMANIT = 'File:Colemanite Boron Minéraux SU.jpg'
ZEYTIN = 'File:Olives Of Cunda.jpg'
SEYTAN = "File:Şeytan Sofrası'ndan Günbatımında Ayvalık Adaları Milli Parkı Görünümü.jpg"
AYVALIK = 'File:Ayvalik seafront.jpg'
KAZ_TERAS = 'File:Altınoluk Cam Teras üzerinden Kazdağı.jpg'
KAZ_DERE = 'File:Kazdagları (14).jpg'
SARIKIZ = 'File:Sarıkız (1).jpg'
MARMARA = "File:Turanköy Doğu Tepe' den Marmara Adası - panoramio.jpg"
SUTUN = 'File:Byzantine column Hagia Sophia March 2008.JPG'
ERDEK = 'File:Erdek Gulf-IMG 20250921 173046~2.jpg'
CUNDA = 'File:Cunda Adası 01.jpg'

BOLUM = dict(
    kimlik='il10_balikesir',
    zaman='2026-12-13 18:00',
    baslik='10 Balıkesir: Marmara adını nereden alıyor?',
    bicim='belgesel',
    ses='Puck',
    hiz=1.08,
    stil='',
    plaka='10',
    il='Balıkesir',
    renk='#4FD1E8',
    sonraki=('11', 'Bilecik'),
    vuruslar=[
        Vurus('Marmara Denizi adını nereden alıyor? Cevabı videonun sonunda.',
              kanca=['MARMARA ADINI', '*NEREDEN ALIYOR?*'],
              gorsel=[Foto(KANCA, odak=(0.5, 0.4), zoom=(1.0, 1.12))]),
        Vurus('Plaka on: Balıkesir. İşte bilmediğin beş şey.',
              harita=True,
              gorsel=[Foto(SAAT, odak=(0.5, 0.4), zoom=(1.0, 1.1), kel='İşte')]),
        Vurus('Bir. Manyas’taki Kuşcenneti, Avrupa Diploması alan Türkiye’deki tek korunan alan. '
              'İlk kez bin dokuz yüz yetmiş altıda aldı.',
              baslik='Diplomalı kuş cenneti',
              gorsel=[Foto(PELIKAN, odak=(0.5, 0.5), zoom=(1.0, 1.12)),
                      Konum('Kuşcenneti', 40.20, 27.97, kel='Avrupa'),
                      Foto(KUS_GOLU, odak=(0.55, 0.5), kel='İlk')],
              sayi=Sayi(yazi='1976', etiket='ilk Avrupa Diploması', kel='bin dokuz')),
        Vurus('İki. Dünyadaki bor rezervlerinin yüzde yetmiş üçü Türkiye’de. En büyük yataklardan biri Bigadiç’te.',
              baslik='Bor hazinesi',
              gorsel=[Foto(ULEKSIT, odak=(0.5, 0.5), zoom=(1.0, 1.15)),
                      Foto(KOLEMANIT, odak=(0.5, 0.5), kel='yüzde'),
                      Konum('Bigadiç', 39.3925, 28.1311, kel='En')],
              sayi=Sayi(73, 'dünya bor rezervi Türkiye’de', kel='yüzde', onek='%')),
        Vurus('Üç. Ayvalık Ticaret Odası’na göre on sekiz bin ton coğrafi işaretli zeytinyağı üretiliyor. '
              'Ama piyasada yüz bin ton Ayvalık zeytinyağı satılıyor.',
              baslik='Üretilenden fazla satılıyor',
              gorsel=[Konum('Ayvalık', 39.3192, 26.6936),
                      Foto(ZEYTIN, odak=(0.5, 0.5), zoom=(1.0, 1.12), kel='on sekiz'),
                      Foto(SEYTAN, odak=(0.5, 0.55), kel='zeytinyağı'),
                      Foto(AYVALIK, odak=(0.6, 0.5), kel='piyasada')],
              sayi=Sayi(yazi='100 BİN TON', etiket='“Ayvalık” adıyla satılan', kel='yüz bin')),
        Vurus('Ama asıl sürpriz sonda. Dört. Kaz Dağları’nın antik adı İda. '
              'Mitolojiye göre Paris, altın elmayı burada Afrodit’e verdi.',
              baslik='Altın elmanın dağı',
              gorsel=[Foto(KAZ_TERAS, odak=(0.6, 0.45), zoom=(1.0, 1.12)),
                      Konum('Kaz Dağları', 39.6800, 26.9500, kel='Kaz'),
                      Foto(KAZ_DERE, odak=(0.5, 0.5), kel='Mitolojiye'),
                      Foto(SARIKIZ, odak=(0.5, 0.45), kel='burada')]),
        Vurus('Ve beş. Marmara Adası’nda antik çağdan beri mermer çıkarılıyor. Bu mermer Ayasofya’da bile var. '
              'Denizin adı da buradan: Marmara, eski Yunancada mermer demek.',
              baslik='Denize adını veren ada',
              gorsel=[Foto(MARMARA, odak=(0.5, 0.5), zoom=(1.0, 1.12)),
                      Konum('Marmara Adası', 40.6200, 27.6300, kel='antik'),
                      Foto(SUTUN, odak=(0.5, 0.45), zoom=(1.0, 1.12), kel='Bu'),
                      Foto(ERDEK, odak=(0.5, 0.45), kel='Denizin')],
              sayi=Sayi(yazi='MARMAROS', etiket='eski Yunanca: “mermer”', kel='eski')),
        Vurus('Balıkesirli bir arkadaşına gönder, bakalım biliyor mu? Yarın plaka on bir: Bilecik.',
              kapanis=True,
              gorsel=[Foto(CUNDA, odak=(0.5, 0.5), zoom=(1.0, 1.1))]),
    ],
    aciklama='''Marmara Denizi adını nereden alıyor? 🌊 Plaka 10: Balıkesir!

1️⃣ Manyas’taki Kuşcenneti Milli Parkı, Avrupa Konseyi’nin A sınıfı Avrupa Diploması’nı alan Türkiye’deki tek korunan alan. Diplomayı ilk kez 1976’da aldı.
2️⃣ Dünyadaki bor rezervlerinin %73’ü Türkiye’de. En büyük yataklardan biri Balıkesir’in Bigadiç ilçesinde.
3️⃣ Ayvalık Ticaret Odası’na göre 18 bin ton coğrafi işaretli zeytinyağı üretiliyor, ama piyasada 100 bin ton “Ayvalık zeytinyağı” satılıyor.
4️⃣ Kaz Dağları’nın antik adı İda. Mitolojiye göre Paris, altın elmayı burada Afrodit’e verdi.
5️⃣ Marmara Adası’nda antik çağdan beri mermer çıkarılıyor; bu mermer Ayasofya’da da kullanıldı. Denizin adı da buradan geliyor: Marmara, eski Yunanca “marmaros” (mermer) kelimesinden.

Balıkesirli bir arkadaşına gönder, bakalım biliyor mu? 📤
Yarın: Plaka 11 Bilecik. Takip et: @hertelden.60snbilgi''',
    etiketler=['#balıkesir', '#marmara', '#plakaplakatürkiye', '#türkiye', '#hertelden'],
    ilk_yorum='Balıkesir’de en sevdiğin yer neresi: Ayvalık mı, Kaz Dağları mı, Erdek mi?',
)
