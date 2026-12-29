from belgesel import *

# Fotoğraflar: Wikimedia Commons (lisans ve yazar açıklamaya otomatik eklenir)
# Kaynaklar: Gümüş ve sikke: TDV İslâm Ansiklopedisi "Gümüşhane" (M. Tuncel, 1996): Bizans adı Argyropolis ("gümüş şehri"
#   anlamında); "Bütün eski kaynakların tasvirlerine göre gümüş yatakları da bu mevkide bulunuyordu"; "Kanûnî Sultan
#   Süleyman (926/1520) ve onun ardından gelen iki padişah da Gümüşhane’de sikke kestirmişlerdi"; "XIX. yüzyılın
#   başlarına gelindiğinde maden yatakları giderek tükendi".
#   Pestil ve köme: Kalkışım & Özdemir, "Pestil ve Köme Teknolojisi", Gümüşhane Üniversitesi 2012 ("Türkiye’de en çok
#   pestilin üretildiği yer Gümüşhane’dir"; köme "ipliklere dizilmiş iç ceviz"in "mükerrer defalar batırılıp
#   kurutulmasıyla" yapılır; "kesinlikle dut şırası veya pekmezi kullanılır"); Milliyet 29.12.2018 (herle: bal, süt, dut
#   şırası, az un; "en az 4 kez batırılmasıyla"); TÜRKPATENT kayıt 62: "Gümüşhane Kömesi", mahreç işareti, 27.12.2004.
#   Karaca Mağarası: KTB, "Caves of Gümüşhane" (Torul, Cebeli köyü; "1550 m high from the sea level"; travertenler
#   "from white to dark blue"; 105 m; 1996'da turizme açıldı). Koordinat: Wikipedia "Karaca Cave".
#   Zigana Tüneli: KGM proje sayfası ("opened to traffic on May 3, 2023"; "the longest in Türkiye"; "reducing the travel
#   time by 30 minutes for cars"); A Haber 3.5.2023 ("2x14,5 kilometre", Torul Köstere – Maçka Başarköy); Wikipedia
#   "Zigana Tunnel (2023)" (14.481 m).
#   Satala: Wikipedia "Satala" (Sadak köyü, Kelkit; 40.0261, 39.5947; Trajan döneminde Legio XV Apollinaris); Livius
#   "Satala (Sadak)"; Hürriyet Daily News 18.11.2022 (Anadolu'da ilk lejyoner mezarlığı). Tanrıça başı: British Museum
#   1873,0820.1 "The Satala Aphrodite" ("Excavated/Findspot: Satala (1872)", MÖ 1. yy, Castellani'den satın alındı,
#   Oda 22'de sergileniyor); BM arşiv çalışması (UCL Discovery): "found in 1872 near Saddak now in the Gümüşhane Province";
#   Wikipedia "Satala Aphrodite" ("found in 1872 by an old man ... digging in his field", "acquired by the British Museum
#   in 1873"). Seste yalnızca "bir tarlada" (köylü ayrıntısı tek anlatıya dayanıyor).
AFRODIT = 'File:Satala Aphrodite Yerevan 2025.jpg'
SATALA_KEMER = 'File:Satala, Roman legionary base, used by XVI Flavia Firma and XV Apollinaris, Cappadocia, Turkey - 52934420941.jpg'
SATALA_KEMERLER = 'File:Satala, Roman legionary base, used by XVI Flavia Firma and XV Apollinaris, Cappadocia, Turkey - 52934868043.jpg'
SATALA_TARLA = 'File:Satala, Roman legionary base, used by XVI Flavia Firma and XV Apollinaris, Cappadocia, Turkey - 52934420726.jpg'
SATALA_KAZI = 'File:Satala, Roman legionary base, used by XVI Flavia Firma and XV Apollinaris, Cappadocia, Turkey - 52934814200.jpg'
KENT = 'File:Gümüşhane Genel.JPG'
SULEY_ESKI = 'File:Süleymaniye4.JPG'
SULEY_EV = 'File:Gümüşhane 30 07 1991 altes Stadthaus im Süleymaniye-Viertel.jpg'
AKCE = 'File:National Museum of Romanian History - Akçe hoard coins (cropped).jpg'
KOME_YAKIN = 'File:Cevizli sucuk, pestil and köme.jpg'
PESTIL_TEZGAH = 'File:Cevizli sucuk and Pestil.jpg'
KOME_TEPSI = 'File:Lokum and köme.jpg'
MAGARA_SUTUN = 'File:Karaca Mağarası (09).jpg'
MAGARA_YOL = 'File:Karaca Mağarası (14).jpg'
MAGARA_PERDE = 'File:Karaca Mağarası (07).jpg'
ZIGANA_DIKEY = 'File:Zigana 2014.jpg'
ZIGANA_VADI = 'File:Zigana 2014-1.jpg'
ZIGANA_YOL = 'File:Gümüşhane road (Photo by Scott Dexter, June 20, 2012) (7884288052).jpg'
DAG = 'File:Gümüşhane Dağları... - panoramio.jpg'

BOLUM = dict(
    kimlik='il29_gumushane',
    zaman='2027-01-01 12:00',
    baslik='29 Gümüşhane: Tarladan çıkan tanrıça bugün Londra’da',
    bicim='belgesel',
    ses='Puck',
    hiz=1.08,
    stil='',
    plaka='29',
    il='Gümüşhane',
    renk='#C7D2FE',
    sonraki=('30', 'Hakkari'),
    vuruslar=[
        Vurus('Gümüşhane’de bir tarladan çıkan tanrıça, bugün Londra’da. Nasıl mı? Cevabı videonun sonunda.',
              kanca=['TARLADAN ÇIKTI', '*LONDRA’DA!*'], kanca_y=1330,
              gorsel=[Foto(AFRODIT, odak=(0.5, 0.36), zoom=(1.0, 1.12)),
                      Foto(SATALA_KEMERLER, odak=(0.3, 0.55), zoom=(1.0, 1.1), kel='Nasıl')]),
        Vurus('Plaka yirmi dokuz: Gümüşhane. İşte bilmediğin beş şey.',
              harita=True,
              gorsel=[Foto(KENT, odak=(0.5, 0.5), zoom=(1.0, 1.1), kel='İşte')]),
        Vurus('Bir. Adı boşuna Gümüşhane değil. Osmanlı burada gümüş çıkardı, '
              'Kanuni de bu şehirde sikke kestirdi.',
              baslik='Gümüşün şehri',
              gorsel=[Foto(SULEY_ESKI, odak=(0.35, 0.45), zoom=(1.0, 1.1)),
                      Foto(SULEY_EV, odak=(0.45, 0.45), zoom=(1.0, 1.1), kel='Osmanlı'),
                      Foto(AKCE, odak=(0.5, 0.45), zoom=(1.0, 1.12), kel='Kanuni')],
              sayi=Sayi(yazi='1520', etiket='Kanuni burada sikke kestirdi', kel='Kanuni')),
        Vurus('İki. Türkiye’de en çok pestil Gümüşhane’de yapılıyor. '
              'Kömede ipe dizilen cevizler, dut şıralı karışıma en az dört kez batırılıyor.',
              baslik='Pestilin başkenti',
              gorsel=[Foto(PESTIL_TEZGAH, odak=(0.3, 0.35), zoom=(1.0, 1.1)),
                      Foto(KOME_TEPSI, odak=(0.6, 0.6), zoom=(1.0, 1.1), kel='Kömede'),
                      Foto(KOME_YAKIN, odak=(0.5, 0.45), zoom=(1.0, 1.12), kel='dut'),
                      Foto(KOME_YAKIN, odak=(0.5, 0.5), zoom=(1.3, 1.42), kel='batırılıyor.')],
              sayi=Sayi(yazi='4 KEZ', etiket='dut şırasına batırılan ceviz', kel='dört')),
        Vurus('Üç. Torul’daki Karaca Mağarası’nda damlataşlar, beyazdan koyu maviye kadar renk değiştiriyor.',
              baslik='Renk değiştiren mağara',
              gorsel=[Konum('Karaca Mağarası', 40.5442, 39.4028),
                      Foto(MAGARA_SUTUN, odak=(0.5, 0.45), zoom=(1.0, 1.1), kel='damlataşlar'),
                      Foto(MAGARA_YOL, odak=(0.5, 0.5), zoom=(1.0, 1.1), kel='beyazdan'),
                      Foto(MAGARA_PERDE, odak=(0.5, 0.45), zoom=(1.0, 1.12), kel='maviye')],
              sayi=Sayi(1550, 'metre yükseklikte bir mağara', kel='damlataşlar', sonek=' m')),
        Vurus('Ama asıl sürpriz sonda. Dört. Zigana Tüneli tam on dört buçuk kilometre. '
              'Türkiye’nin en uzun karayolu tüneli!',
              baslik='En uzun tünel',
              gorsel=[Foto(ZIGANA_DIKEY, odak=(0.5, 0.5), zoom=(1.0, 1.12)),
                      Foto(ZIGANA_VADI, odak=(0.45, 0.5), zoom=(1.0, 1.1), kel='Zigana'),
                      Foto(ZIGANA_YOL, odak=(0.55, 0.6), zoom=(1.0, 1.1), kel='Türkiye’nin'),
                      Foto(ZIGANA_DIKEY, odak=(0.5, 0.65), zoom=(1.25, 1.35), kel='karayolu')],
              sayi=Sayi(yazi='14,5 KM', etiket='Türkiye’nin en uzun karayolu tüneli', kel='on')),
        Vurus('Ve beş. Kelkit’teki Satala, bir Roma lejyon üssüydü. Bin sekiz yüz yetmiş ikide '
              'burada bir tarlada bronz bir tanrıça başı bulundu. '
              'Ertesi yıl British Museum’a satıldı. Bugün hâlâ Londra’da sergileniyor!',
              baslik='Tarladaki tanrıça',
              gorsel=[Konum('Satala', 40.0261, 39.5947),
                      Foto(SATALA_KEMER, odak=(0.62, 0.45), zoom=(1.0, 1.1), kel='Bin'),
                      Foto(SATALA_TARLA, odak=(0.5, 0.6), zoom=(1.0, 1.1), kel='tarlada'),
                      Foto(AFRODIT, odak=(0.5, 0.4), zoom=(1.05, 1.18), kel='bronz')],
              sayi=Sayi(yazi='1872', etiket='Satala’da bulundu, bugün Londra’da', kel='Ertesi')),
        Vurus('Gümüşhaneli bir arkadaşına gönder, bakalım biliyor mu? Yarın plaka otuz: Hakkari.',
              kapanis=True,
              gorsel=[Foto(DAG, odak=(0.5, 0.5), zoom=(1.0, 1.1))]),
    ],
    aciklama='''Gümüşhane’de bir tarladan çıkan tanrıça, bugün Londra’da. Nasıl mı? 🤔 Plaka 29: Gümüşhane!

1️⃣ Adı boşuna Gümüşhane değil: Bizans döneminde şehrin adı “gümüş şehri” anlamına gelen Argyropolis’ti. Osmanlı döneminde burada gümüş madenleri işletildi; Kanuni Sultan Süleyman 1520’de Gümüşhane’de sikke kestirdi. Madenler 19. yüzyılın başında tükendi.
2️⃣ Türkiye’de en çok pestil Gümüşhane’de üretiliyor. Kömede ipe dizilen cevizler; dut şırası, süt, bal ve biraz undan yapılan herleye en az 4 kez batırılıp kurutuluyor. Gümüşhane kömesi 2004’te coğrafi işaretle tescillendi.
3️⃣ Torul’da, 1.550 m yükseklikteki Karaca Mağarası’nın damlataş ve travertenleri beyazdan koyu maviye renk değiştiriyor. Mağara 1996’da turizme açıldı.
4️⃣ 3 Mayıs 2023’te açılan Zigana Tüneli, her biri yaklaşık 14,5 km’lik iki tüpüyle Türkiye’nin en uzun karayolu tüneli. Trabzon–Gümüşhane yolunu otomobiller için yaklaşık 30 dakika kısalttı.
5️⃣ Kelkit’teki Satala (bugünkü Sadak köyü), Roma’nın doğu sınırında bir lejyon üssüydü. 1872’de burada bir tarlada, 2.000 yılı aşkın bronz bir tanrıça başı bulundu. İstanbul ve Roma’daki antikacılardan geçen “Satala Afroditi” 1873’te British Museum’a satıldı ve bugün Londra’da sergileniyor! 🏛️

Gümüşhaneli bir arkadaşına gönder 📤
Yarın: Plaka 30 Hakkari. Takip et: @hertelden.60snbilgi''',
    etiketler=['#gümüşhane', '#pestil', '#plakaplakatürkiye', '#türkiye', '#hertelden'],
    ilk_yorum='Gümüşhane’de en sevdiğin şey ne? Pestil mi, köme mi, Zigana mı?',
)
