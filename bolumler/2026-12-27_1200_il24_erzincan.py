from belgesel import *

# Fotoğraflar: Wikimedia Commons (lisans ve yazar açıklamaya otomatik eklenir)
# Kaynaklar: Taş Yol: Daily Sabah / AA 29.5.2018 (1870'te başladı, 132 yıl, yöre halkı ilkel aletlerle, devlet desteğiyle;
#   Kemaliye–Divriği arası, Fırat boyunca, 7 km, 38 tünel, kayalıklar 400–500 m; dangerousroads.org "dünyanın en tehlikeli yolu");
#   NTV / AA 7.6.2021 (1870–2002, Karanlık Kanyon, "kazma küreklerle", "tamamen insan gücüyle"); DHA 10.2.2022 (2002'de
#   ulaşıma açıldı, 7 km, 38 tünel). Uzunluk ve tünel sayısı kaynaklarda farklı (NTV: 10 km, 45 tünel), o yüzden seste yok.
#   Tulum peyniri: Türk Patent coğrafi işaret belgesi No. 30 (Erzincan Tulum Peyniri, menşe adı, tescil 29.8.2001; Akkaraman
#   koyun sütü, en az %95; "Erzincan ilinin 1500 m ve daha üzeri rakımlı yaylaları"; "keçi ve koyun derisi tulumlara" ya da
#   gıdaya uygun ambalaja basılır; en az 4 ay olgunlaşır); NTV 27.5.2025 (AB'de korumalı menşe adı tescili).
#   Girlevik: Wikipedia "Gürlevik Waterfalls" (Erzincan'ın 29 km güneydoğusu, traverten); CNN Türk / Milliyet haberleri
#   (kışın büyük bölümü donuyor, buz sarkıtları oluşuyor).
#   Deprem: Wikipedia "1939 Erzincan earthquake" (27.12.1939, 01.57, Mw 7,8; "old site was entirely abandoned and a new
#   settlement was founded a little further to the north"). Yayın günü 87. yıl dönümü; ölü sayısı seste verilmedi.
#   Mama Hatun: TDV İslâm Ansiklopedisi "Mama Hatun" (Saltuklu melikesi, 1191'de tahta çıktı, 1201'de tahttan indirildi) ve
#   "Mama Hatun Külliyesi" (Tercan; kümbet 12. yy sonu–13. yy başı, mimar Ahlatlı Ebü'n-Nemâ b. Mufaddal, 13 nişli yuvarlak
#   duvar; kervansaray 13. yy başı). "İlk kadın hükümdar" iddiası kaynakta yok, kullanılmadı.
# Not: Commons'ta donmuş Girlevik fotoğrafı bulunamadı; "Kışın" kelimesinde konum iğnesi gösteriliyor.
TASYOL = 'File:Kemaliye Taş Yolu and Karanlik Kanyon.jpg'
KANYON = 'File:Kemaliye fırat.jpg'
KEMALIYE = "File:Kemaliye'ye Panoramik Bir Bakış.jpg"
YESIL = 'File:Yeşilin ve Mavinin Gölgesinde Kemaliye.jpg'
FIRAT = 'File:Fıratın Gölgesinde Kemaliye.jpg'
OVA = 'File:Erzincan Ovası 17 06 88 Munzur Dağları 1.jpg'
DAG = 'File:Erzincan Ova 17 06 88 Munzur Dağları 2A.jpg'
ALTINTEPE = 'File:Erzincan Ovası 18 06 1988 bei Altıntepe.jpg'
ULUCAMI = 'File:Erzincan Ulu Camii in 2006 2846.jpg'
TULUM = 'File:Tulum peyniri.jpg'
MINI = 'File:Mini tulum cheese.jpg'
SELALE = 'File:Girlevik Waterfall, Erzincan, Turkey.jpg'
KUMBET = 'File:Tercan,kümbet1.jpg'
KERVAN = 'File:Tercan caravanserai 2786.jpg'
KAPI = 'File:Tercan caravanserai 2734.jpg'

BOLUM = dict(
    kimlik='il24_erzincan',
    zaman='2026-12-27 12:00',
    baslik='24 Erzincan: 132 yılda biten yol',
    bicim='belgesel',
    ses='Puck',
    hiz=1.08,
    stil='',
    plaka='24',
    il='Erzincan',
    renk='#3DDC97',
    sonraki=('25', 'Erzurum'),
    vuruslar=[
        Vurus('Erzincan’da yapımı tam yüz otuz iki yıl süren bir yol var. Neden bu kadar uzun? Cevabı videonun sonunda.',
              kanca=['132 YILDA', '*BİTEN YOL*'],
              gorsel=[Foto(TASYOL, odak=(0.42, 0.42), zoom=(1.0, 1.12)),
                      Foto(KANYON, odak=(0.5, 0.45), zoom=(1.0, 1.12), kel='Neden')]),
        Vurus('Plaka yirmi dört: Erzincan. İşte bilmediğin beş şey.',
              harita=True,
              gorsel=[Foto(OVA, odak=(0.5, 0.45), zoom=(1.0, 1.1), kel='İşte')]),
        Vurus('Bir. Erzincan tulum peyniri bin beş yüz metreyi aşan yaylalarda yapılıyor. '
              'Geleneksel olarak deri tulumlarda olgunlaşıyor.',
              baslik='Yaylanın tulum peyniri',
              gorsel=[Foto(TULUM, odak=(0.5, 0.55), zoom=(1.0, 1.12)),
                      Foto(DAG, odak=(0.5, 0.35), zoom=(1.0, 1.1), kel='yaylalarda'),
                      Foto(MINI, odak=(0.5, 0.55), zoom=(1.0, 1.12), kel='Geleneksel')],
              sayi=Sayi(1500, 'metreyi aşan yaylalarda', kel='bin', sonek=' m')),
        Vurus('İki. Girlevik Şelalesi yazın yemyeşil. Kışın ise donup dev buz sarkıtlarına dönüşüyor!',
              baslik='Kışın donan şelale',
              gorsel=[Foto(SELALE, odak=(0.55, 0.45), zoom=(1.0, 1.14)),
                      Konum('Girlevik Şelalesi', 39.59, 39.73, kel='Kışın')]),
        Vurus('Üç. Seksen yedi yıl önce bugün, büyük Erzincan depremi oldu. '
              'Eski şehir terk edildi, yenisi biraz kuzeyde kuruldu.',
              baslik='Yeniden kurulan şehir',
              gorsel=[Foto(ALTINTEPE, odak=(0.5, 0.5), zoom=(1.0, 1.1)),
                      Konum('Erzincan', 39.7500, 39.4900, kel='büyük'),
                      Foto(OVA, odak=(0.3, 0.6), zoom=(1.15, 1.25), kel='Eski'),
                      Foto(ULUCAMI, odak=(0.55, 0.4), zoom=(1.0, 1.12), kel='yenisi')],
              sayi=Sayi(yazi='1939', etiket='27 Aralık, Erzincan depremi', kel='depremi')),
        Vurus('Ama asıl sürpriz sonda. Dört. Tercan’daki bu kümbet, bir kadın hükümdarın adını taşıyor: '
              'Saltuklu melikesi Mama Hatun.',
              baslik='Kadın hükümdarın kümbeti',
              gorsel=[Foto(KERVAN, odak=(0.45, 0.45), zoom=(1.0, 1.12)),
                      Konum('Tercan', 39.7781, 40.3878, kel='Tercan'),
                      Foto(KUMBET, odak=(0.5, 0.4), zoom=(1.0, 1.12), kel='hükümdarın'),
                      Foto(KAPI, odak=(0.35, 0.5), zoom=(1.0, 1.12), kel='Saltuklu')],
              sayi=Sayi(yazi='1191', etiket='yılında tahta çıktı', kel='melikesi')),
        Vurus('Ve beş. Kemaliye’deki Taş Yol’u halk, Karanlık Kanyon’un kayalarına kazma kürekle oydu. '
              'Bin sekiz yüz yetmişte başladı, iki bin ikide bitti. Dünyanın en tehlikeli yollarından biri sayılıyor!',
              baslik='132 yıllık Taş Yol',
              gorsel=[Konum('Kemaliye', 39.2617, 38.4961),
                      Foto(TASYOL, odak=(0.45, 0.5), zoom=(1.0, 1.12), kel='Karanlık'),
                      Foto(TASYOL, odak=(0.2, 0.35), zoom=(1.3, 1.42), kel='kazma'),
                      Foto(FIRAT, odak=(0.5, 0.5), zoom=(1.0, 1.12), kel='Bin'),
                      Foto(YESIL, odak=(0.6, 0.5), zoom=(1.0, 1.12), kel='Dünyanın')],
              sayi=Sayi(132, 'yılda tamamlandı', kel='bitti', sonek=' yıl')),
        Vurus('Erzincanlı bir arkadaşına gönder, bakalım biliyor mu? Yarın plaka yirmi beş: Erzurum.',
              kapanis=True,
              gorsel=[Foto(KEMALIYE, odak=(0.5, 0.5), zoom=(1.0, 1.1))]),
    ],
    aciklama='''Erzincan’da yapımı tam 132 yıl süren bir yol var! 🪨 Plaka 24: Erzincan!

1️⃣ Erzincan tulum peyniri, ilin 1.500 m ve üzerindeki yaylalarında Akkaraman koyununun sütüyle yapılıyor. Geleneksel olarak keçi ve koyun derisinden tulumlara basılıp en az 4 ay olgunlaşıyor. 2001’de coğrafi işaret aldı, 2025’te Avrupa Birliği’nde de tescillendi.
2️⃣ Erzincan’a yaklaşık 29 km uzaklıktaki Girlevik Şelalesi, traverten bir yamaçtan dökülüyor. Yazın yemyeşil; kışın ise büyük bölümü donup dev buz sarkıtlarına dönüşüyor.
3️⃣ 27 Aralık 1939 gecesi (saat 01.57) büyük Erzincan depremi oldu (7,8). Eski şehir terk edildi, yeni Erzincan biraz kuzeyde kuruldu. Bugün depremin 87. yıl dönümü; hayatını kaybedenleri saygıyla anıyoruz.
4️⃣ Tercan’daki Mama Hatun Kümbeti, Saltuklu melikesi Mama Hatun’un adını taşıyor. Mama Hatun 1191’de tahta çıkan bir kadın hükümdardı. 12. yüzyıl sonu ile 13. yüzyıl başında yapılan kümbeti 13 nişli yuvarlak bir duvar çeviriyor; yanında kervansarayı ve hamamıyla bir külliye var.
5️⃣ Kemaliye’deki Taş Yol, Fırat kıyısındaki Karanlık Kanyon’un kayalarına oyuldu. 1870’te başlayan yol, yöre halkının kazma kürekle, zaman zaman da devletin desteğiyle yürüttüğü çalışmayla ancak 2002’de tamamlandı: tam 132 yıl! Yaklaşık 7 km’lik yolda onlarca tünel var ve dünyanın en tehlikeli yolları arasında gösteriliyor.

Erzincanlı bir arkadaşına gönder 📤
Yarın: Plaka 25 Erzurum. Takip et: @hertelden.60snbilgi''',
    etiketler=['#erzincan', '#kemaliye', '#plakaplakatürkiye', '#türkiye', '#hertelden'],
    ilk_yorum='Taş Yol’u duymuş muydun? Erzincan’da en sevdiğin yer neresi?',
)
