from belgesel import *

# Fotoğraflar: Wikimedia Commons (lisans ve yazar açıklamaya otomatik eklenir)
# Kaynaklar: Tuz Mağarası: AA (Bengü Türk 26.11.2023), İHA (Milliyet 14.12.2025), AA (Habertürk 20.1.2019).
#   Yaran: Kültür ve Turizm Bakanlığı YAKEGM, "Traditional Sohbet Meetings" (UNESCO 2010). Ad ve Kara Tegin: TDV İslâm Ansiklopedisi "Çankırı".
#   Çorakyerler: Erol, Yavuz, Tarhan 2021 (MTA Doğal Kaynaklar ve Ekonomi Bülteni 31), AA (Habertürk 10.9.2024, 29.7.2025).
# Not: Kanca ve 5. bilgideki fosil fotoğrafları aynı hayvan gruplarından, başka müzelerdeki örneklerdir (Çorakyerler'den değil).
ZURAFA = 'File:Kruger National Park (ZA), Giraffe -- 2024 -- 0431.jpg'
ZURAFA2 = 'File:006 Giraffe portrait in the Lake Manyara National Park Photo by Giles Laurent.jpg'
SAMO = 'File:Fossils at Hezheng Paleozoological Museum 20.jpg'
GENEL = 'File:General view of Çankırı.jpeg'
TUZ1 = 'File:Çankırı Salt Cave.jpg'
TUZ2 = 'File:ÇANKIRI Salt Cave, YERALTI TUZ ŞEHRİ - Murat Özsoy 13.jpg'
TUZ3 = 'File:ÇANKIRI Salt Cave, YERALTI TUZ ŞEHRİ - Murat Özsoy 01.jpg'
YARAN = 'File:Çankırı Müzesi yaran.jpg'
SOKAK = 'File:Çankırı 149.jpg'
TEPE = 'File:Çankırı 160.jpg'
MANZARA = 'File:Çankırı 154.jpg'
KALEDEN = 'File:Çankırı (Kaleden).jpg'
HIPP = 'File:Fossils at Hezheng Paleozoological Museum 16.jpg'
SIRTLAN = 'File:Adcrocuta eximia - Naturhistorisches Museum Wien.jpg'
KAYA = 'File:Fossils at Hezheng Paleozoological Museum 32.jpg'
DIORAMA = 'File:Çankırı Müzesi fosilleşme.jpg'
FIL = 'File:Choerolophodon sp 435.jpg'
KAPLAN = 'File:Machairodus giganteus 01.jpg'

BOLUM = dict(
    kimlik='il18_cankiri',
    zaman='2026-12-21 18:00',
    baslik='18 Çankırı: Burada zürafalar mı yaşıyordu?',
    bicim='belgesel',
    ses='Puck',
    hiz=1.08,
    stil='',
    plaka='18',
    il='Çankırı',
    renk='#7DD3FC',
    sonraki=('19', 'Çorum'),
    vuruslar=[
        Vurus('Çankırı’da bir zamanlar zürafalar mı yaşıyordu? Cevabı videonun sonunda.',
              kanca=['ÇANKIRI’DA', '*ZÜRAFALAR MI?*'],
              gorsel=[Foto(ZURAFA, odak=(0.4, 0.3), zoom=(1.0, 1.1)),
                      Foto(SAMO, odak=(0.5, 0.4), zoom=(1.05, 1.15), kel='Cevabı')]),
        Vurus('Plaka on sekiz: Çankırı. İşte bilmediğin beş şey.',
              harita=True,
              gorsel=[Foto(GENEL, odak=(0.45, 0.5), zoom=(1.0, 1.1), kel='İşte')]),
        Vurus('Bir. Yerin yüz elli metre altında dev bir tuz mağarası var. '
              'Hititler döneminden beri burada tuz çıkarıldığı düşünülüyor.',
              baslik='Yerin altında tuz',
              gorsel=[Foto(TUZ1, odak=(0.5, 0.5), zoom=(1.0, 1.12)),
                      Foto(TUZ2, odak=(0.3, 0.45), zoom=(1.0, 1.12), kel='dev'),
                      Konum('Tuz Mağarası', 40.5444, 33.7596, kel='Hititler'),
                      Foto(TUZ3, odak=(0.55, 0.5), zoom=(1.0, 1.12), kel='çıkarıldığı')],
              sayi=Sayi(150, 'yerin altında', kel='yüz elli', sonek=' m')),
        Vurus('İki. Çankırı’nın yaran sohbetleri UNESCO listesinde. '
              'Sohbet, müzik ve sofra bir arada; kuralları ise yazısız.',
              baslik='UNESCO’lu sohbetler',
              gorsel=[Foto(YARAN, odak=(0.3, 0.55), zoom=(1.0, 1.1)),
                      Foto(YARAN, odak=(0.82, 0.55), zoom=(1.15, 1.25), kel='Sohbet, müzik'),
                      Foto(SOKAK, odak=(0.5, 0.5), zoom=(1.0, 1.1), kel='kuralları')],
              sayi=Sayi(yazi='2010', etiket='UNESCO listesinde', kel='UNESCO')),
        Vurus('Üç. Şehrin antik adı Gangra’ydı. Zamanla Kengırı, sonra Çankırı oldu. '
              'Kalenin tepesi ise şehri fetheden Karatekin’in adını taşıyor.',
              baslik='Gangra’dan Çankırı’ya',
              gorsel=[Foto(TEPE, odak=(0.3, 0.35), zoom=(1.0, 1.12)),
                      Konum('Çankırı Kalesi', 40.6040, 33.6170, kel='Zamanla'),
                      Foto(MANZARA, odak=(0.5, 0.45), zoom=(1.0, 1.1), kel='Kalenin')]),
        Vurus('Ama asıl sürpriz sonda. Dört. Şehrin hemen dışında çeyrek asırdır kazı yapılıyor. '
              'Kırk üç türe ait dört bin üç yüzden fazla fosil çıktı.',
              baslik='4.300 fosillik kazı',
              gorsel=[Foto(HIPP, odak=(0.5, 0.45), zoom=(1.0, 1.12)),
                      Konum('Çorakyerler', 40.6250, 33.6400, kel='Şehrin'),
                      Foto(KAYA, odak=(0.5, 0.5), zoom=(1.0, 1.12), kel='kazı'),
                      Foto(SIRTLAN, odak=(0.45, 0.5), zoom=(1.0, 1.12), kel='dört bin')],
              sayi=Sayi(4300, 'fosil, 43 türden', kel='dört bin', sonek='+')),
        Vurus('Ve beş. Yaklaşık sekiz, dokuz milyon yıl önce burada zürafalar yaşıyordu! '
              'Yanlarında fillerin ataları, gergedanlar ve kılıç dişli kaplanlar da vardı.',
              baslik='Çankırı’da zürafalar',
              gorsel=[Foto(DIORAMA, odak=(0.5, 0.5), zoom=(1.0, 1.12)),
                      Foto(ZURAFA2, odak=(0.3, 0.25), zoom=(1.0, 1.12), kel='zürafalar'),
                      Foto(FIL, odak=(0.62, 0.5), zoom=(1.0, 1.12), kel='fillerin'),
                      Foto(KAPLAN, odak=(0.45, 0.55), zoom=(1.0, 1.12), kel='kılıç')],
              sayi=Sayi(yazi='8-9', etiket='milyon yıl önce', kel='sekiz')),
        Vurus('Çankırılı bir arkadaşına gönder, bakalım biliyor mu? Yarın plaka on dokuz: Çorum.',
              kapanis=True,
              gorsel=[Foto(KALEDEN, odak=(0.5, 0.5), zoom=(1.0, 1.1))]),
    ],
    aciklama='''Çankırı’da bir zamanlar zürafalar mı yaşıyordu? 🦒 Plaka 18: Çankırı!

1️⃣ Çankırı Tuz Mağarası yerin yaklaşık 150 metre altında. Burada Hititler döneminden beri kaya tuzu çıkarıldığı düşünülüyor; içeride tuza oyulmuş kabartmalar ve heykeller var.
2️⃣ Çankırı’nın yaran sohbetleri, “Geleneksel Sohbet Toplantıları” adıyla 2010’da UNESCO İnsanlığın Somut Olmayan Kültürel Mirası Listesi’ne girdi. Sohbet, müzik ve yemek bir arada; kuralları yazısız.
3️⃣ Şehrin antik adı Gangra. Selçuklu ve Osmanlı döneminde Kengırı, Cumhuriyet döneminde resmen Çankırı oldu. Kalenin bulunduğu tepe, Malazgirt’ten (1071) sonra şehri alan Türk komutanı Kara Tegin’in (Karatekin) adını taşıyor.
4️⃣ Şehir merkezine 3-4 km uzaklıktaki Çorakyerler’de çeyrek asırdır kazı yapılıyor. 43 türe ait 4.300’den fazla numaralı fosil bulundu.
5️⃣ Fosiller yaklaşık 7-9 milyon yıl öncesine ait: 4 zürafa türü, fillerin ataları, gergedanlar, sırtlanlar ve kılıç dişli kaplanlar. Burada bulunan yeni bir türe de şehrin antik adından “Gangraia” adı verildi.

Çankırılı bir arkadaşına gönder 📤
Yarın: Plaka 19 Çorum. Takip et: @hertelden.60snbilgi''',
    etiketler=['#çankırı', '#fosil', '#plakaplakatürkiye', '#türkiye', '#hertelden'],
    ilk_yorum='Çankırı’da zürafaların yaşadığını biliyor muydun? Çankırı’da en sevdiğin yer neresi?',
)
