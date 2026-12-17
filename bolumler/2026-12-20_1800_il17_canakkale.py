from belgesel import *

# Fotoğraflar: Wikimedia Commons (lisans ve yazar açıklamaya otomatik eklenir)
# KSERKSES: 16. yy gravürü (Rijksmuseum), arkasında gemilerden köprü. KIRBAC: 1909 tarihli kitap çizimi (kamu malı).
KSERKSES = 'File:Koning Xerxes Perzische koningen (serietitel) Series Regum Persarum (..) (serietitel), RP-P-1982-120.jpg'
KIRBAC = 'File:Xerxes lash sea.JPG'
ORDU = 'File:Crossing the Hellespont - Samuel Woodforde.jpg'
FIRTINA = 'File:Aivazovsky - Ship in a storm (cropped).jpg'
SAAT = 'File:Çanakkale Saat Kulesi 11.04.2024.jpg'
AT1 = 'File:Cheval de Troie de Çanakkale.jpg'
AT2 = 'File:Çanakkale trojan horse.jpg'
AT3 = 'File:Movie trojan horse.JPG'
ARISTO = 'File:Aristotle Altemps Inv8575.jpg'
ASSOS1 = 'File:Temple Of Athena (Assos).jpg'
ASSOS2 = 'File:Assos Antik Liman 3 (26072023).jpg'
KOPRU1 = 'File:1915 Çanakkale Bridge 20220327.jpg'
KOPRU2 = 'File:1915 Çanakkale Bridge 2.jpg'
KOPRU3 = 'File:Tower of 1915 Çanakkale Bridge.jpg'
NUSRET1 = 'File:Replica of the Turkish minelayer "Nusret".jpg'
NUSRET2 = 'File:Çanakkale Nusret mine layer 027.jpg'
ZIRHLI = 'File:HMS Irresistible abandoned 18 March 1915.jpg'
ABIDE1 = 'File:Çanakkale Şehitler Abidesi 2022.jpg'
ABIDE2 = 'File:Çanakkale Şehitler Abidesi.jpg'

BOLUM = dict(
    kimlik='il17_canakkale',
    zaman='2026-12-20 18:00',
    baslik='17 Çanakkale: Bir kral bu denizi neden kırbaçlattı?',
    bicim='belgesel',
    ses='Puck',
    hiz=1.08,
    stil='',
    plaka='17',
    il='Çanakkale',
    renk='#FF6B5E',
    sonraki=('18', 'Çankırı'),
    vuruslar=[
        Vurus('Bir kral bu denizi neden kırbaçlattı? Cevabı videonun sonunda.',
              kanca=['BU DENİZ NEDEN', '*KIRBAÇLANDI?*'],
              gorsel=[Foto(KSERKSES, odak=(0.5, 0.2), zoom=(1.12, 1.24)),
                      Foto(KIRBAC, odak=(0.5, 0.45), zoom=(1.02, 1.1), kel='Cevabı')]),
        Vurus('Plaka on yedi: Çanakkale. İşte bilmediğin beş şey.',
              harita=True,
              gorsel=[Foto(SAAT, odak=(0.5, 0.3), zoom=(1.0, 1.1), kel='İşte')]),
        Vurus('Bir. Sahildeki on iki metrelik Truva atı, Hollywood’dan geldi. '
              'Truva filminde kullanıldı, sonra Türkiye’ye hediye edildi.',
              baslik='Hollywood’dan gelen at',
              gorsel=[Foto(AT1, odak=(0.55, 0.35), zoom=(1.0, 1.12)),
                      Foto(AT2, odak=(0.47, 0.45), zoom=(1.0, 1.12), kel='Hollywood’dan'),
                      Foto(AT3, odak=(0.6, 0.45), zoom=(1.0, 1.12), kel='sonra')],
              sayi=Sayi(12, 'yüksekliğinde', kel='on iki', sonek=' m')),
        Vurus('İki. Filozof Aristoteles, yaklaşık üç yıl Assos’ta yaşadı. '
              'Felsefe dersleri verdi, deniz canlılarını inceledi.',
              baslik='Aristoteles burada yaşadı',
              gorsel=[Foto(ARISTO, odak=(0.5, 0.4), zoom=(1.0, 1.12)),
                      Konum('Assos', 39.4878, 26.3369, kel='yaklaşık'),
                      Foto(ASSOS1, odak=(0.5, 0.4), zoom=(1.0, 1.12), kel='Felsefe'),
                      Foto(ASSOS2, odak=(0.75, 0.5), zoom=(1.0, 1.1), kel='deniz')],
              sayi=Sayi(3, 'Assos’ta yaşadı', kel='Felsefe', onek='~', sonek=' yıl')),
        Vurus('Üç. Bin dokuz yüz on beş Çanakkale Köprüsü’nün iki kulesi arasında iki bin yirmi üç metre var. '
              'Bu, dünyanın en uzun asma köprü açıklığı.',
              baslik='Dünyanın en uzunu',
              gorsel=[Foto(KOPRU1, odak=(0.45, 0.5), zoom=(1.0, 1.1)),
                      Foto(KOPRU3, odak=(0.45, 0.35), zoom=(1.0, 1.12), kel='iki kulesi'),
                      Foto(KOPRU2, odak=(0.55, 0.4), zoom=(1.0, 1.14), kel='Bu, dünyanın')],
              sayi=Sayi(2023, 'iki kule arası', kel='iki bin', sonek=' m')),
        Vurus('Ama asıl sürpriz sonda. Dört. Küçük Nusret gemisi, bir gecede yirmi altı mayın döşedi. '
              'On gün sonra, on sekiz Mart’ta, dev zırhlılar o mayınlara çarptı.',
              baslik='26 mayınlık gece',
              gorsel=[Foto(ABIDE1, odak=(0.5, 0.35), zoom=(1.0, 1.1)),
                      Foto(NUSRET1, odak=(0.45, 0.5), zoom=(1.0, 1.1), kel='Küçük'),
                      Foto(NUSRET2, odak=(0.62, 0.45), zoom=(1.0, 1.12), kel='yirmi altı'),
                      Foto(ZIRHLI, odak=(0.52, 0.5), zoom=(1.0, 1.1), kel='dev')],
              sayi=Sayi(26, 'mayın, tek gecede', kel='yirmi altı')),
        Vurus('Ve beş. Pers kralı Kserkses, ordusunu geçirmek için boğaza köprü kurdurdu. Fırtına köprüyü yıktı. '
              'Öfkelenen kral, Herodot’a göre denize üç yüz kırbaç vurdurdu.',
              baslik='Kırbaçlanan boğaz',
              gorsel=[Foto(KSERKSES, odak=(0.5, 0.25), zoom=(1.25, 1.36)),
                      Foto(ORDU, odak=(0.68, 0.55), zoom=(1.0, 1.1), kel='ordusunu'),
                      Foto(FIRTINA, odak=(0.45, 0.5), zoom=(1.0, 1.12), kel='Fırtına'),
                      Foto(KIRBAC, odak=(0.5, 0.45), zoom=(1.02, 1.12), kel='Herodot’a')],
              sayi=Sayi(300, 'kırbaç', kel='üç yüz')),
        Vurus('Çanakkaleli bir arkadaşına gönder, bakalım biliyor mu? Yarın plaka on sekiz: Çankırı.',
              kapanis=True,
              gorsel=[Foto(ABIDE2, odak=(0.6, 0.5), zoom=(1.0, 1.1))]),
    ],
    aciklama='''Bir kral bu denizi neden kırbaçlattı? 🌊 Plaka 17: Çanakkale!

1️⃣ Sahildeki Truva atı, 2004 yapımı Truva filminde kullanıldı. 12,4 metre yüksekliğinde, yaklaşık 12 ton. Film şirketi Türkiye’ye hediye etti.
2️⃣ Aristoteles, MÖ 340’lı yıllarda yaklaşık üç yıl Assos’ta yaşadı; burada ders verdi, deniz canlılarını inceledi.
3️⃣ 1915 Çanakkale Köprüsü’nün orta açıklığı 2.023 metre: asma köprülerde dünya rekoru. 318 metrelik kuleleri 18 Mart’ı simgeliyor.
4️⃣ Nusret, 8 Mart 1915 gecesi Erenköy Koyu’na 26 mayın döşedi. 18 Mart’ta Boğaz’ı geçmeye çalışan zırhlılar bu mayınlara çarptı.
5️⃣ MÖ 480 dolaylarında Pers kralı Kserkses, ordusunu geçirmek için Boğaz’a köprü kurdurdu. Fırtına köprüyü yıkınca, Herodot’un anlattığına göre denize 300 kırbaç vurdurdu ve suya pranga attırdı.

Çanakkaleli bir arkadaşına gönder, bakalım biliyor mu? 📤
Yarın: Plaka 18 Çankırı. Takip et: @hertelden.60snbilgi''',
    etiketler=['#çanakkale', '#truva', '#plakaplakatürkiye', '#türkiye', '#hertelden'],
    ilk_yorum='Denizi kırbaçlatan kralı daha önce duymuş muydun? Çanakkale’de en sevdiğin yer neresi?',
)
