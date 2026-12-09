from belgesel import *

# Fotoğraflar: Wikimedia Commons (lisans ve yazar açıklamaya otomatik eklenir)
KALEICI = 'File:Antalya kaleiçi 2.jpg'
FALEZ = 'File:Falezlerden Antalya Konyaaltı Plajına doğru bir görünüm.jpg'
DUDEN1 = 'File:Lower Duden Falls.jpg'
DUDEN2 = 'File:Lower Düden Waterfall.jpg'
KIMERA = 'File:Mount Chimera, Antalya, Turkey.jpg'
YANARTAS2 = 'File:The eternal fires of Chimera in Lycia where the myth of the Chimera takes place, Mount Chimaera, Yanartaş, Turkey (12834951845).jpg'
ALEV = 'File:Chimera Fire 00279 nevit.jpg'
ASPENDOS1 = 'File:Aspendos Theatre, Turkey.jpg'
ASPENDOS2 = 'File:Aspendos Theatre, Turkey (86552).jpg'
ASPENDOS3 = 'File:Aspendos Theatre, Turkey (39045).jpg'
SERA_HAVA = 'File:Kumluca.JPG'
DOMATES = 'File:Domates serası.JPG'
AVOKADO = 'File:Avocado On Tree.jpg'
IKONA = 'File:Icône de Saint-Nicolas, galerie Tretiakov.- Moscou,.jpg'
NOEL_HEYKEL = 'File:Demre Modern Nikolaus Monument.jpg'
KILISE = 'File:St. Nicholas Church, Demre 5895.jpg'
KILISE_IC = 'File:St. Nicholas Church, Demre 5406.jpg'
MYRA = 'File:Myra Rock Tombs.jpg'

BOLUM = dict(
    kimlik='il07_antalya',
    zaman='2026-12-10 18:00',
    baslik='07 Antalya: Noel Baba aslında Antalyalı mı?',
    bicim='belgesel',
    ses='Charon',
    hiz=1.08,
    stil='Read like a curious, energetic documentary narrator:',
    plaka='07',
    il='Antalya',
    renk='#FFB13B',
    sonraki=('08', 'Artvin'),
    vuruslar=[
        Vurus('Noel Baba aslında Antalyalı mı? Cevabı videonun sonunda.',
              kanca=['NOEL BABA', '*ANTALYALI MI?*'],
              gorsel=[Foto(NOEL_HEYKEL, odak=(0.55, 0.32), zoom=(1.0, 1.14))]),
        Vurus('Plaka sıfır yedi: Antalya. İşte bilmediğin beş şey.',
              harita=True,
              gorsel=[Foto(KALEICI, odak=(0.45, 0.55), zoom=(1.0, 1.1), kel='İşte')]),
        Vurus('Bir. Düden Şelalesi, kırk metre yükseklikten doğrudan Akdeniz’e dökülüyor.',
              baslik='Denize dökülen şelale',
              gorsel=[Foto(DUDEN1, odak=(0.32, 0.62), zoom=(1.0, 1.12)), Foto(DUDEN2, odak=(0.38, 0.55), kel='doğrudan')],
              sayi=Sayi(40, 'metreden doğrudan denize', kel='kırk', sonek=' m')),
        Vurus('İki. Olimpos’taki Yanartaş’ta kayalardan sızan gaz, en az iki bin yıldır kendi kendine yanıyor. '
              'Antik çağda burada ateş püskürten Kimera’nın yaşadığına inanılıyordu.',
              baslik='2.000 yıllık ateş',
              gorsel=[Konum('Yanartaş', 36.4317, 30.4561),
                      Foto(KIMERA, odak=(0.5, 0.62), zoom=(1.0, 1.15), kel='kayalardan'),
                      Foto(YANARTAS2, odak=(0.45, 0.45), kel='Antik'),
                      Foto(ALEV, odak=(0.55, 0.45), zoom=(1.0, 1.15), kel='Kimera')],
              sayi=Sayi(2000, 'yıldır sönmüyor', kel='iki bin', sonek='+')),
        Vurus('Ama asıl sürpriz sonda. Üç. Aspendos Tiyatrosu yaklaşık bin sekiz yüz elli yaşında, '
              've hâlâ opera ve bale sahneleniyor.',
              baslik='Hâlâ çalışan tiyatro',
              gorsel=[Foto(ASPENDOS2, odak=(0.5, 0.55), zoom=(1.0, 1.1)),
                      Konum('Aspendos', 36.9389, 31.1722, kel='Üç'),
                      Foto(ASPENDOS1, odak=(0.5, 0.6), kel='Tiyatrosu'),
                      Foto(ASPENDOS3, odak=(0.6, 0.5), kel='hâlâ')],
              sayi=Sayi(1850, 'yaşında', kel='bin sekiz', onek='~')),
        Vurus('Dört. Türkiye’deki seraların yüzde kırk biri Antalya’da. Avokadonun da yarısından fazlası buradan çıkıyor.',
              baslik='Seraların başkenti',
              gorsel=[Foto(SERA_HAVA, odak=(0.5, 0.62), zoom=(1.05, 1.2)), Foto(DOMATES, odak=(0.5, 0.5), kel='Antalya’da'),
                      Foto(AVOKADO, odak=(0.42, 0.55), zoom=(1.0, 1.12), kel='Avokadonun')],
              sayi=Sayi(41, 'Türkiye’deki seraların', kel='yüzde', onek='%')),
        Vurus('Ve beş. Noel Baba’ya ilham veren Aziz Nikolaos, rivayete göre Patara’da doğdu, Demre’de piskoposluk yaptı. '
              'Bin seksen yedide denizciler kalıntılarını İtalya’ya, Bari’ye götürdü.',
              baslik='Noel Baba’nın şehri',
              gorsel=[Foto(IKONA, odak=(0.5, 0.3), zoom=(1.0, 1.12)),
                      Konum('Patara', 36.2633, 29.3150, kel='Patara’da'),
                      Konum('Demre', 36.2453, 29.9853, kel='Demre’de'),
                      Foto(MYRA, odak=(0.5, 0.45), kel='Bin seksen'),
                      Foto(KILISE, odak=(0.55, 0.5), kel='denizciler'),
                      Foto(KILISE_IC, odak=(0.5, 0.55), kel='Bari’ye')],
              sayi=Sayi(yazi='1087', etiket='Kalıntıları Bari’ye götürüldü', kel='Bin seksen')),
        Vurus('Antalyalı bir arkadaşına gönder, bakalım biliyor mu? Yarın plaka sıfır sekiz: Artvin.',
              kapanis=True,
              gorsel=[Foto(FALEZ, odak=(0.5, 0.5), zoom=(1.0, 1.1))]),
    ],
    aciklama='''Noel Baba aslında Antalyalı mı? 🎅 Plaka 07: Antalya!

1️⃣ Düden Şelalesi 40 metre yükseklikten doğrudan Akdeniz’e dökülüyor.
2️⃣ Olimpos’taki Yanartaş’ta kayalardan sızan gaz en az 2.000 yıldır kendiliğinden yanıyor. Antik çağda burada ateş püskürten Kimera’nın yaşadığına inanılıyordu.
3️⃣ Aspendos Tiyatrosu yaklaşık 1.850 yaşında ve hâlâ opera ve bale festivaline ev sahipliği yapıyor.
4️⃣ Türkiye’deki sera alanlarının %41’i Antalya’da (TÜİK 2025). Avokadonun %58’i de buradan.
5️⃣ Noel Baba’ya ilham veren Aziz Nikolaos, rivayete göre Patara’da doğdu; 4. yüzyılda Myra’da (bugünkü Demre) piskoposluk yaptı. 1087’de denizciler kalıntılarını İtalya’nın Bari kentine götürdü.

Antalyalı bir arkadaşına gönder, bakalım biliyor mu? 📤
Yarın: Plaka 08 Artvin. Takip et: @hertelden.60snbilgi''',
    etiketler=['#antalya', '#noelbaba', '#plakaplakatürkiye', '#türkiye', '#hertelden'],
    ilk_yorum='Antalya’da en sevdiğin yer neresi: Kaleiçi mi, Olimpos mu, Aspendos mu?',
)
