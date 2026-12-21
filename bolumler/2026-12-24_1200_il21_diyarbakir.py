from belgesel import *

# Fotoğraflar: Wikimedia Commons (lisans ve yazar açıklamaya otomatik eklenir)
# Kaynaklar: Kara Amid: TDV İslâm Ansiklopedisi "Diyarbakır" (Osmanlı döneminde "Kara Âmid"; Nâsır-ı Hüsrev 1046: kara taştan sur).
#   Surlar: UNESCO/ICOMOS değerlendirmesi 1488 (toplam 5.800 m, Dışkale'de 82 burç); Dünya Mirası 2015
#   ("Diyarbakır Kalesi ve Hevsel Bahçeleri Kültürel Peyzajı").
#   Dört Ayaklı Minare: Atlas Obscura (500 yılı aşkın, 7 kez geçme rivayeti), TGRT/İHA 21.5.2025 (~540 yıllık).
#   Malabadi Köprüsü: TDV İslâm Ansiklopedisi "Köprü" (büyük açıklık 38,60 m; Hasankeyf'ten sonra en büyük açıklıklı ikinci);
#   Wikipedia "Malabadi Bridge" (1146/47–1154, Artuklu Timurtaş). "Dünyanın en geniş taş kemeri" iddiası doğrulanmadığı için kullanılmadı.
#   Zerzevan Mithras Tapınağı: Dicle Üniversitesi kazı sayfası (ana kayaya oyulmuş yeraltı tapınağı, gizli ayinler, yalnızca erkekler),
#   AA/Habertürk 25.6.2026 (1.700 yıl önce mühürlenerek kapatıldı), UNESCO geçici listesi 2020.
KALE = 'File:Zerzevan Kalesi 3.jpg'
KALE_KAPI = 'File:Zerzevan Kalesi kapı.jpg'
KALE_HAVA = 'File:Zerzevan Kalesi (havadan, 2016).jpg'
KALE_YOL = 'File:Zerzevan Kalesi 1.jpg'
KALE_KILISE = 'File:Zerzevan Kalesi Kilise.jpg'
KALE_OVA = 'File:Zerzevan Kalesi 4.jpg'
SEHIR = 'File:Diyarbakır Surları ve Cami.jpg'
SURICI = 'File:Diyarbakır Suriçi.jpg'
TASEV = 'File:Diyarbakır Taş Evleri.jpg'
KARA_SUR = 'File:Benim kadrajimdan Diyarbakır surları.jpg'
YEDI_KARDES = 'File:Diyarbakır old walls Yedi Kardeş Burçu 1087.jpg'
SURLAR = 'File:Diyarbakır surları.jpg'
KECI = 'File:Diyarbakır old walls Keçi Burcu 2624 in 2005.jpg'
HEVSEL = 'File:Hevsel Bahçeleri.jpg'
MINARE = 'File:Minareya Çarling Amed 2010.JPG'
MINARE_SOKAK = 'File:Dört Ayaklı Minare.jpg'
MINARE_CAMI = 'File:Diyarbakır Sheikh Matar Mosque 7932.jpg'
MINARE_YAZI = 'File:Diyarbakır Sheikh Matar Mosque Minaret in 2024 7019.jpg'
MALABADI = 'File:Malabadi Bridge 4.jpg'
MALABADI_YAN = 'File:Turecko most Malabadi (02).jpg'
MALABADI2 = 'File:Malabadi Bridge 2.jpg'
ONGOZLU = 'File:On Gözlü Köprü.jpg'

BOLUM = dict(
    kimlik='il21_diyarbakir',
    zaman='2026-12-24 12:00',
    baslik='21 Diyarbakır: Kalenin altındaki gizli tapınak',
    bicim='belgesel',
    ses='Puck',
    hiz=1.08,
    stil='',
    plaka='21',
    il='Diyarbakır',
    renk='#FB7185',
    sonraki=('22', 'Edirne'),
    vuruslar=[
        Vurus('Diyarbakır’da bu kalenin altında, gizli bir tapınak bulundu. Kime adanmıştı? Cevabı videonun sonunda.',
              kanca=['KALENİN ALTINDA', '*GİZLİ TAPINAK*'], kanca_y=1300,
              gorsel=[Foto(KALE, odak=(0.6, 0.32), zoom=(1.0, 1.14)),
                      Foto(KALE_KAPI, odak=(0.5, 0.4), zoom=(1.0, 1.12), kel='Kime')]),
        Vurus('Plaka yirmi bir: Diyarbakır. İşte bilmediğin beş şey.',
              harita=True,
              gorsel=[Foto(SEHIR, odak=(0.5, 0.5), zoom=(1.0, 1.1), kel='İşte')]),
        Vurus('Bir. Şehrin eski adı Amid. Osmanlı’da “Kara Amid” de denirdi; surları ve evleri kara bazalttan.',
              baslik='Kara Amid',
              gorsel=[Foto(SURICI, odak=(0.5, 0.45), zoom=(1.0, 1.12)),
                      Foto(TASEV, odak=(0.5, 0.45), zoom=(1.0, 1.12), kel='“Kara'),
                      Foto(KARA_SUR, odak=(0.5, 0.45), zoom=(1.0, 1.12), kel='surları')]),
        Vurus('İki. Surlar yaklaşık altı kilometre, tam seksen iki burç! Hevsel Bahçeleri’yle birlikte UNESCO Dünya Mirası.',
              baslik='Altı kilometrelik sur',
              gorsel=[Foto(YEDI_KARDES, odak=(0.5, 0.3), zoom=(1.0, 1.12)),
                      Foto(SURLAR, odak=(0.6, 0.5), zoom=(1.0, 1.12), kel='seksen'),
                      Foto(KECI, odak=(0.45, 0.35), zoom=(1.0, 1.12), kel='Hevsel'),
                      Foto(HEVSEL, odak=(0.5, 0.5), zoom=(1.0, 1.12), kel='UNESCO')],
              sayi=Sayi(82, 'burç, 5,8 km sur', kel='seksen')),
        Vurus('Üç. Dört Ayaklı Minare, beş asırdır dört taş sütunun üstünde. '
              'Rivayete göre altından yedi kez geçenin dileği kabul olur.',
              baslik='Dört ayaklı minare',
              gorsel=[Foto(MINARE, odak=(0.6, 0.35), zoom=(1.0, 1.12)),
                      Foto(MINARE_SOKAK, odak=(0.47, 0.45), zoom=(1.0, 1.12), kel='sütunun'),
                      Foto(MINARE_CAMI, odak=(0.2, 0.45), zoom=(1.0, 1.1), kel='Rivayete'),
                      Foto(MINARE_YAZI, odak=(0.5, 0.5), zoom=(1.0, 1.1), kel='geçenin')],
              sayi=Sayi(7, 'kez geç, dilek tut', kel='yedi', sonek=' kez')),
        Vurus('Ama asıl sürpriz sonda. Dört. Silvan’daki Malabadi Köprüsü’nün tek kemeri otuz sekiz buçuk metre! '
              'Hem de sekiz asırlık.',
              baslik='Dev taş kemer',
              gorsel=[Foto(MALABADI, odak=(0.45, 0.45), zoom=(1.0, 1.12)),
                      Konum('Malabadi Köprüsü', 38.1536, 41.2038, kel='Silvan’daki'),
                      Foto(MALABADI_YAN, odak=(0.35, 0.45), zoom=(1.0, 1.12), kel='kemeri'),
                      Foto(MALABADI2, odak=(0.4, 0.45), zoom=(1.0, 1.12), kel='Hem')],
              sayi=Sayi(38.6, 'metre, tek kemer', kel='otuz', sonek=' m')),
        Vurus('Ve beş. Zerzevan Kalesi’nin altındaki tapınak, gizemli tanrı Mithras’a adanmıştı. '
              'Kayaya oyulan bu odada, yalnızca erkeklerin katıldığı gizli ayinler yapılırdı.',
              baslik='Mithras’ın gizli tapınağı',
              gorsel=[Foto(KALE_HAVA, odak=(0.5, 0.5), zoom=(1.0, 1.12)),
                      Konum('Zerzevan Kalesi', 37.6081, 40.4993, kel='altındaki'),
                      Foto(KALE_YOL, odak=(0.6, 0.4), zoom=(1.0, 1.12), kel='Mithras’a'),
                      Foto(KALE_KILISE, odak=(0.4, 0.45), zoom=(1.0, 1.12), kel='Kayaya'),
                      Foto(KALE_OVA, odak=(0.5, 0.5), zoom=(1.0, 1.12), kel='erkeklerin'),
                      Foto(KALE_KAPI, odak=(0.5, 0.5), zoom=(1.1, 1.25), kel='gizli')],
              sayi=Sayi(1700, 'yıl önce mühürlendi', kel='gizli')),
        Vurus('Diyarbakırlı bir arkadaşına gönder, bakalım biliyor mu? Yarın plaka yirmi iki: Edirne.',
              kapanis=True,
              gorsel=[Foto(ONGOZLU, odak=(0.5, 0.5), zoom=(1.0, 1.1))]),
    ],
    aciklama='''Diyarbakır’da bir kalenin altında, gizli ayinlerin yapıldığı bir tapınak bulundu! 🔥 Plaka 21: Diyarbakır!

1️⃣ Şehrin eski adı Amid (Amida). Osmanlı döneminde “Kara Amid” diye de anıldı; surları ve eski evleri kara bazalt taşından yapılmış. Gezgin Nâsır-ı Hüsrev 1046’da şehrin “kara taştan” surlarını anlatmıştı.
2️⃣ Diyarbakır surlarının toplam uzunluğu yaklaşık 5,8 km; dış surlarda 82 burç var. Surlar, Dicle’ye uzanan Hevsel Bahçeleri’yle birlikte 2015’ten beri UNESCO Dünya Mirası Listesi’nde.
3️⃣ Dört Ayaklı Minare, 500 yılı aşkın süredir dört taş sütunun üzerinde duruyor. Rivayete göre sütunların arasından 7 kez geçip dilek tutanın dileği kabul oluyor.
4️⃣ Silvan’daki Malabadi Köprüsü’nü Artuklular 1146–1154 yılları arasında yaptırdı. Sivri kemerinin açıklığı 38,60 metre; TDV İslâm Ansiklopedisi’ne göre Anadolu’da Hasankeyf Köprüsü’nden sonra en büyük açıklıklı ikinci tarihî köprü.
5️⃣ Çınar’daki Zerzevan Kalesi, Roma İmparatorluğu’nun doğu sınırındaki bir garnizondu. Kazılarda kalenin altında, ana kayaya oyulmuş bir Mithras tapınağı ortaya çıktı. Mithras, ayinleri gizli tutulan ve yalnızca erkeklerin katılabildiği bir gizem dininin tanrısıydı. Girişteki yazıta göre tapınak yaklaşık 1.700 yıl önce mühürlenerek kapatıldı. Zerzevan Kalesi ve Mithras Tapınağı 2020’den beri UNESCO Dünya Mirası Geçici Listesi’nde.

Diyarbakırlı bir arkadaşına gönder 📤
Yarın: Plaka 22 Edirne. Takip et: @hertelden.60snbilgi''',
    etiketler=['#diyarbakır', '#zerzevan', '#plakaplakatürkiye', '#türkiye', '#hertelden'],
    ilk_yorum='Zerzevan Kalesi’ni duymuş muydun? Diyarbakır’da en sevdiğin yer neresi?',
)
