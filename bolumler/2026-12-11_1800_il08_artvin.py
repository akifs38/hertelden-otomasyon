from belgesel import *

# Fotoğraflar: Wikimedia Commons (lisans ve yazar açıklamaya otomatik eklenir)
YUSUFELI = 'File:Yusufeli.jpg'
VADI08 = 'File:Yusufeli Çoruh Valley 08.jpg'
VADI04 = 'File:Yusufeli Çoruh Valley 04.jpg'
VADI10 = 'File:Yusufeli Çoruh Valley 10.jpg'
ARTVIN = 'File:General view of Artvin from the small town of Svet, Prokudin-Gorsky.jpg'
CAMILI = 'File:The Camili (Macahel) 1.jpg'
CAMILI_EV = 'File:The Camili (Macahel) 19.jpg'
ARI = 'File:Honeybee - Balarısı 02.jpg'
KARAGOL1 = 'File:Borçka Karagöl 2.jpg'
KARAGOL2 = 'File:Borçka-Karagöl Nature Park 13.jpg'
KARAGOL3 = 'File:Borçka Karagöl 1.jpg'
SAVSAT_VADI = 'File:Şavşat - Yavuzköy ve Düzenli Köyü.jpg'
SAVSAT_EV = 'File:Şavşat Evleri - Artvin.jpg'
DERINER_TERAS = 'File:Çoruh Nehri 5.jpg'
DERINER = 'File:Deriner Barajı, Çoruh Nehri-Artvin.jpg'
HATILA = 'File:Artvin Hatila Vadisi manzarası- Ağustos 2018.jpg'

BOLUM = dict(
    kimlik='il08_artvin',
    zaman='2026-12-11 18:00',
    baslik='08 Artvin: Yedi kez taşınan ilçe',
    bicim='belgesel',
    ses='Puck',
    hiz=1.08,
    stil='',
    plaka='08',
    il='Artvin',
    renk='#A6E35A',
    sonraki=('09', 'Aydın'),
    vuruslar=[
        Vurus('Bir ilçe tam yedi kez taşınır mı? Cevabı videonun sonunda.',
              kanca=['YEDİ KEZ', '*TAŞINAN İLÇE*'],
              gorsel=[Foto(YUSUFELI, odak=(0.3, 0.55), zoom=(1.0, 1.12))]),
        Vurus('Plaka sıfır sekiz: Artvin. İşte bilmediğin beş şey.',
              harita=True,
              gorsel=[Foto(ARTVIN, odak=(0.5, 0.5), zoom=(1.0, 1.1), kel='İşte')]),
        Vurus('Bir. Macahel’deki Camili, iki bin beşten beri Türkiye’nin ilk ve tek biyosfer rezervi. '
              'Saf Kafkas arısı hâlâ burada yaşıyor.',
              baslik='Türkiye’nin tek biyosfer rezervi',
              gorsel=[Konum('Camili', 41.4786, 41.8989),
                      Foto(CAMILI, odak=(0.5, 0.5), zoom=(1.0, 1.12), kel='iki bin'),
                      Foto(CAMILI_EV, odak=(0.45, 0.45), kel='ilk'),
                      Foto(ARI, odak=(0.5, 0.5), zoom=(1.0, 1.15), kel='Saf')],
              sayi=Sayi(yazi='2005', etiket='UNESCO biyosfer rezervi', kel='iki bin')),
        Vurus('İki. Borçka’daki Karagöl, bir heyelanla oluştu. En derin yeri yirmi beş metre.',
              baslik='Heyelanın yarattığı göl',
              gorsel=[Foto(KARAGOL1, odak=(0.45, 0.5), zoom=(1.0, 1.12)),
                      Foto(KARAGOL2, odak=(0.5, 0.5), kel='bir'),
                      Foto(KARAGOL3, odak=(0.5, 0.6), kel='En')],
              sayi=Sayi(25, 'metre derinlik', kel='yirmi', sonek=' m')),
        Vurus('Üç. Şavşat, iki bin on beşte sakin şehir unvanı aldı. Türkiye’nin onuncu sakin şehri oldu.',
              baslik='Sakin şehir Şavşat',
              gorsel=[Foto(SAVSAT_VADI, odak=(0.5, 0.55), zoom=(1.0, 1.12)),
                      Konum('Şavşat', 41.2417, 42.3639, kel='sakin'),
                      Foto(SAVSAT_EV, odak=(0.5, 0.5), kel='Türkiye’nin')],
              sayi=Sayi(10, 'Türkiye’nin sakin şehri', kel='onuncu', sonek='.')),
        Vurus('Ama asıl sürpriz sonda. Dört. Deriner Barajı iki yüz kırk dokuz metre. '
              'Yıllarca Türkiye’nin en yüksek barajıydı.',
              baslik='Eski rekortmen',
              gorsel=[Foto(DERINER_TERAS, odak=(0.5, 0.55), zoom=(1.0, 1.12)),
                      Foto(DERINER, odak=(0.55, 0.4), zoom=(1.0, 1.12), kel='Deriner'),
                      Konum('Deriner Barajı', 41.1697, 41.8703, kel='Yıllarca')],
              sayi=Sayi(249, 'metre yükseklik', kel='iki yüz', sonek=' m')),
        Vurus('Ve beş. Yusufeli, yüz elli iki yıllık tarihinde yedi kez taşındı. '
              'Son taşınmanın sebebi, Türkiye’nin en yüksek barajı: İki yüz yetmiş beş metrelik Yusufeli Barajı. '
              'Eski ilçe merkezi artık suların altında.',
              baslik='Suların altındaki ilçe',
              gorsel=[Foto(YUSUFELI, odak=(0.3, 0.6), zoom=(1.05, 1.18)),
                      Konum('Yusufeli', 40.8203, 41.5431, kel='tarihinde'),
                      Foto(VADI08, odak=(0.5, 0.55), kel='Son'),
                      Foto(VADI04, odak=(0.5, 0.6), kel='İki yüz'),
                      Foto(VADI10, odak=(0.5, 0.6), kel='Eski')],
              sayi=Sayi(7, 'kez taşındı', kel='yedi', sonek=' KEZ')),
        Vurus('Artvinli bir arkadaşına gönder, bakalım biliyor mu? Yarın plaka sıfır dokuz: Aydın.',
              kapanis=True,
              gorsel=[Foto(HATILA, odak=(0.5, 0.5), zoom=(1.0, 1.1))]),
    ],
    aciklama='''Bir ilçe tam 7 kez taşınır mı? 🏠 Plaka 08: Artvin!

1️⃣ Macahel’deki Camili, 2005’ten beri Türkiye’nin ilk ve tek UNESCO biyosfer rezervi. Saf Kafkas arı ırkı hâlâ burada yaşıyor.
2️⃣ Borçka’daki Karagöl bir heyelanla oluştu; en derin yeri 25 metre. 2002’den beri tabiat parkı.
3️⃣ Şavşat 2015’te Cittaslow (sakin şehir) unvanı aldı ve Türkiye’nin 10. sakin şehri oldu.
4️⃣ Çoruh üzerindeki Deriner Barajı 249 metre. Yusufeli’ne kadar Türkiye’nin en yüksek barajıydı.
5️⃣ Yusufeli, 152 yıllık tarihinde 7 kez taşındı. Son taşınmanın sebebi 275 metrelik Yusufeli Barajı, Türkiye’nin en yüksek barajı. Eski ilçe merkezi artık baraj gölünün altında.

Artvinli bir arkadaşına gönder, bakalım biliyor mu? 📤
Yarın: Plaka 09 Aydın. Takip et: @hertelden.60snbilgi''',
    etiketler=['#artvin', '#yusufeli', '#plakaplakatürkiye', '#türkiye', '#hertelden'],
    ilk_yorum='Artvin’de en sevdiğin yer neresi: Macahel mi, Karagöl mü, Şavşat mı?',
)
