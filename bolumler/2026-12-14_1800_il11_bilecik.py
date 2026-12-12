from belgesel import *

# Fotoğraflar: Wikimedia Commons (lisans ve yazar açıklamaya otomatik eklenir)
KALE = 'File:Bilecik Kalesi 2024-10-27 12.35.05 1791056663.jpeg'
SEHIR = 'File:Bilecik - Samet Berber.jpg'
MEZAR = 'File:Ertuğrul Gazi mezarı.jpg'
TURBE = 'File:Die letzte Ruhestätte des Ertuğrul Gazi.jpg'
EDEBALI = 'File:Bilecik - Şeyh Edebali türbesi.jpg'
KOZA = 'File:Silkworm cocoons in Japan for Yuki tsumugi.jpg'
BOCEK = 'File:Bombyx mori Morus Zetarra marugatze zuhaitzean1.JPG'
BILECIK = 'File:Bilecik.jpg'
LAVABO = 'File:Infinity mirror, hand-washing sink and wardrobes in the spa of Amantaka luxury Resort & Hotel in Luang Prabang Laos.jpg'
LAVABO2 = 'File:Hand-washing sinks of Amantaka Suite Amantaka luxury Resort & Hotel Luang Prabang Laos.jpg'
BOZUYUK = 'File:Kasımpaşa Mosque, Bozuyuk, Turkey.jpg'
METRIS = 'File:Metristepe Zafer Anıtı, Bozüyük 2025-04-06 16.26.02 1791034651.jpeg'
METRIS_HAVA = 'File:Metristepe Zafer Anıtı, Bozüyük 2025-04-06 16.44.37 1791034303.jpeg'
IMARET = 'File:Nilüfer Hatun Imaret in January 2023 01.jpg'
NILUFER = 'File:Bursa Hüdavendigar nilüfer çayı.jpg'

BOLUM = dict(
    kimlik='il11_bilecik',
    zaman='2026-12-14 18:00',
    baslik='11 Bilecik: Bir düğünde fethedilen şehir',
    bicim='belgesel',
    ses='Puck',
    hiz=1.08,
    stil='',
    plaka='11',
    il='Bilecik',
    renk='#FF7A59',
    sonraki=('12', 'Bingöl'),
    vuruslar=[
        Vurus('Bir şehir, bir düğünde mi fethedildi? Cevabı videonun sonunda.',
              kanca=['BİR DÜĞÜNDE', '*FETHEDİLEN ŞEHİR?*'],
              gorsel=[Foto(KALE, odak=(0.45, 0.42), zoom=(1.0, 1.12))]),
        Vurus('Plaka on bir: Bilecik. İşte bilmediğin beş şey.',
              harita=True,
              gorsel=[Foto(SEHIR, odak=(0.55, 0.5), zoom=(1.0, 1.1), kel='İşte')]),
        Vurus('Bir. Osmanlı Devleti, Bilecik’in Söğüt ilçesinde doğdu. '
              'Ertuğrul Gazi Söğüt’te, Şeyh Edebali Bilecik’te yatıyor.',
              baslik='İmparatorluğun beşiği',
              gorsel=[Foto(MEZAR, odak=(0.45, 0.6), zoom=(1.0, 1.12)),
                      Foto(TURBE, odak=(0.5, 0.55), kel='Söğüt'),
                      Konum('Söğüt', 40.0186, 30.1806, kel='Ertuğrul'),
                      Foto(EDEBALI, odak=(0.5, 0.45), zoom=(1.0, 1.1), kel='Şeyh')],
              sayi=Sayi(yazi='600+ YIL', etiket='sürecek bir imparatorluk', kel='Osmanlı')),
        Vurus('İki. Bilecik yüzyıllarca ipeğiyle ünlüydü. '
              'Bin beş yüz elli beşte bir gezgin, burada ipek dokunduğunu yazdı.',
              baslik='İpek şehri',
              gorsel=[Foto(KOZA, odak=(0.5, 0.5), zoom=(1.0, 1.15)),
                      Foto(BOCEK, odak=(0.45, 0.6), kel='Bin'),
                      Foto(BILECIK, odak=(0.5, 0.5), kel='burada')],
              sayi=Sayi(yazi='1555', etiket='ipekli kumaş kaydı', kel='Bin')),
        Vurus('Üç. Evindeki lavabo Bilecikli olabilir. '
              'Şirkete göre Türkiye’nin seramik banyo ihracatının yarıdan fazlası, Bozüyük’teki VitrA’dan.',
              baslik='Lavabolar buradan',
              gorsel=[Foto(LAVABO, odak=(0.5, 0.62), zoom=(1.0, 1.14)),
                      Konum('Bozüyük', 39.9078, 30.0367, kel='Bilecikli'),
                      Foto(BOZUYUK, odak=(0.5, 0.45), kel='Şirkete'),
                      Foto(LAVABO2, odak=(0.3, 0.6), zoom=(1.0, 1.12), kel='yarıdan')],
              sayi=Sayi(yazi='%50+', etiket='seramik banyo ihracatı (şirkete göre)', kel='yarıdan')),
        Vurus('Ama asıl sürpriz sonda. Dört. İkinci İnönü Zaferi, Bozüyük’teki Metristepe’de kazanıldı. '
              'Mustafa Kemal’in “makûs talih” telgrafı bu zafer içindi.',
              baslik='Makûs talihin yenildiği tepe',
              gorsel=[Foto(METRIS, odak=(0.45, 0.42), zoom=(1.0, 1.12)),
                      Foto(METRIS_HAVA, odak=(0.45, 0.55), kel='Metristepe'),
                      Foto(METRIS, odak=(0.62, 0.62), zoom=(1.3, 1.42), kel='telgrafı')],
              sayi=Sayi(yazi='1921', etiket='II. İnönü Zaferi', kel='İkinci')),
        Vurus('Ve beş. Rivayete göre Osman Gazi, Bilecik’i bir düğün baskınıyla aldı. '
              'Gelin Holofira, Orhan Gazi’yle evlenip Nilüfer Hatun oldu. Bursa’nın Nilüfer Çayı adını ondan alıyor.',
              baslik='Düğünde gelen fetih',
              gorsel=[Konum('Bilecik', 40.1426, 29.9793),
                      Foto(KALE, odak=(0.45, 0.65), zoom=(1.1, 1.22), kel='Bilecik'),
                      Foto(IMARET, odak=(0.5, 0.5), zoom=(1.0, 1.12), kel='Gelin'),
                      Foto(NILUFER, odak=(0.5, 0.5), zoom=(1.0, 1.1), kel='Bursa’nın')],
              sayi=Sayi(yazi='1299', etiket='Bilecik’in fethi', kel='düğün')),
        Vurus('Bilecikli bir arkadaşına gönder, bakalım biliyor mu? Yarın plaka on iki: Bingöl.',
              kapanis=True,
              gorsel=[Foto(SEHIR, odak=(0.6, 0.5), zoom=(1.05, 1.15))]),
    ],
    aciklama='''Bir şehir, bir düğünde mi fethedildi? 💍⚔️ Plaka 11: Bilecik!

1️⃣ 600 yılı aşan Osmanlı Devleti, Bilecik’in Söğüt ilçesinde doğdu. Ertuğrul Gazi’nin türbesi Söğüt’te, Osman Gazi’nin kayınpederi Şeyh Edebali’nin türbesi Bilecik’te.
2️⃣ Bilecik yüzyıllarca ipeğiyle ünlüydü: 1555’te Avrupalı gezgin Hans Dernschwam burada ipekli kumaş dokunduğunu yazdı. 1855’te şehirde 4 ipek iplikhanesi vardı.
3️⃣ VitrA’nın seramik banyo ürünleri fabrikaları Bozüyük’te. Şirkete göre Türkiye’nin seramik sağlık gereçleri ihracatının yarısından fazlası onlardan.
4️⃣ II. İnönü Zaferi’nin (1921) kazanıldığı Metristepe Bozüyük’te. Mustafa Kemal’in “Siz orada yalnız düşmanı değil, milletin makûs talihini de yendiniz” telgrafı, buradan gelen zafer haberine cevaptı.
5️⃣ Rivayete göre Osman Gazi, Bilecik’i 1299’da tekfurun düğününe baskın yaparak aldı. Gelin Holofira (Yarhisar tekfurunun kızı), Orhan Gazi’yle evlenip Nilüfer Hatun oldu. Bursa’daki Nilüfer Çayı adını ondan alıyor.

Bilecikli bir arkadaşına gönder, bakalım biliyor mu? 📤
Yarın: Plaka 12 Bingöl. Takip et: @hertelden.60snbilgi''',
    etiketler=['#bilecik', '#osmanlı', '#plakaplakatürkiye', '#türkiye', '#hertelden'],
    ilk_yorum='Bilecik’te en sevdiğin yer neresi: Söğüt mü, Osmaneli mi, Bozüyük mü?',
)
