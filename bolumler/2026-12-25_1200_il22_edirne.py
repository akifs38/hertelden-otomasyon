from belgesel import *

# Fotoğraflar: Wikimedia Commons (lisans ve yazar açıklamaya otomatik eklenir)
# Kaynaklar: Darüşşifa: Kıranlar & Koçak 2017, Balkan Med J 34(3) (Mimar Hayreddin, 1484–1488; müzik ve uğraşı tedavisi);
#   Daily Sabah/AA 9.10.2014 (su, ses, koku ve müzikle tedavi; Evliya Çelebi: 10 kişilik heyet haftada 3 gün çalardı);
#   Wikipedia "Complex of Sultan Bayezid II Health Museum" (1997'den beri müze, 2004 Avrupa Konseyi Müze Ödülü).
#   Başkent: TDV İslâm Ansiklopedisi "Edirne" (fetih tarihi tartışmalı, 1361 ağır basıyor; 1453'ten sonra başşehir İstanbul oldu;
#   Fatih 1452–53 kışında İstanbul seferini Edirne'de hazırladı). Wikipedia "Edirne Province": 1363–1453 başkent.
#   Selimiye: Edirne Vergi Dairesi yayını (A. Usal 2006: Sinan 80 yaşında, "ustalık eserim", minareler 70,89 m, üçer şerefe);
#   Wikipedia "Selimiye Mosque, Edirne" (1568/69–1574/75, UNESCO 2011).
#   Sınır: Wikipedia "Edirne Province" (Yunanistan'a sınırı olan tek il; Bulgaristan ve Yunanistan'a komşu),
#   Wikipedia "Greece–Turkey border" (sınır çoğunlukla Meriç/Evros nehrini izler).
#   Kırkpınar: Guinness World Records "Oldest competition, Wrestling" ("oldest continuously sanctioned sporting competition",
#   14. yy ortasından beri); Medyascope 6.7.2026 (665. Kırkpınar, başpehlivan Erkan Taş).
# Not: Selimiye'deki "ters lale"nin Commons'ta fotoğrafı bulunamadığı için o bilgi yerine sınır bilgisi kullanıldı.
SIFAHANE = 'File:Sultan Bayezid II Health Museum buildings interior of domed room in 2017 3109.jpg'
HEKIM = 'File:Edirne Health Museum 6229.jpg'
AVLU = 'File:Sultan Bayezid II Health Museum buildings south courtyard hospital in 2017 3100.jpg'
ECZANE = 'File:Edirne Health Museum 6242.jpg'
HAVADAN = 'File:Kirkpinar, The Centuries-Old Struggle.jpg'
ESKI_GUN = 'File:Turkey (Edirne) View of Old Mosque from 15th century at sunset time.jpg'
ESKI_DIS = 'File:Eski Cami, Edirne 47.JPG'
ESKI_IC = 'File:Eski Cami, Edirne 37.JPG'
SELIMIYE = 'File:Selimiye Mosque in Edirne 01.jpg'
SINAN = 'File:Edirne Selimiye Mosque from distance 023.jpg'
SELIMIYE_IC = 'File:Selimiye Mosque Mosque 0175.jpg'
MINARE = 'File:Edirne Selimiye Mosque Exterior NW corner in 2017 3147.jpg'
KOPRU = 'File:Edirne Meriç Bridge in 2017 3412.jpg'
KOPRU_YAN = 'File:MeriçBridgeEdirne.JPG'
NEHIR = 'File:Edirne Meriç Bridge in 2017 003.jpg'
HEYKEL = 'File:Kurtdereli&KelAliço&KocaYusuf (2).JPG'
ARENA = 'File:KırkpınarArena.JPG'
GECE = 'File:Selimiye Mosque at night.JPG'

BOLUM = dict(
    kimlik='il22_edirne',
    zaman='2026-12-25 12:00',
    baslik='22 Edirne: Hastaları müzikle tedavi eden hastane',
    bicim='belgesel',
    ses='Puck',
    hiz=1.08,
    stil='',
    plaka='22',
    il='Edirne',
    renk='#C084FC',
    sonraki=('23', 'Elazığ'),
    vuruslar=[
        Vurus('Edirne’de beş yüz yıl önce, hastalar müzikle tedavi ediliyordu. Nasıl? Cevabı videonun sonunda.',
              kanca=['500 YIL ÖNCE', '*MÜZİKLE TEDAVİ*'], kanca_y=1300,
              gorsel=[Foto(HEKIM, odak=(0.5, 0.35), zoom=(1.0, 1.14)),
                      Foto(SIFAHANE, odak=(0.5, 0.72), zoom=(1.0, 1.12), kel='Nasıl')]),
        Vurus('Plaka yirmi iki: Edirne. İşte bilmediğin beş şey.',
              harita=True,
              gorsel=[Foto(HAVADAN, odak=(0.5, 0.35), zoom=(1.0, 1.1), kel='İşte')]),
        Vurus('Bir. İstanbul’dan önce Osmanlı’nın başkenti Edirne’ydi. Fatih, fethe burada hazırlandı.',
              baslik='İstanbul’dan önce başkent',
              gorsel=[Foto(ESKI_GUN, odak=(0.6, 0.45), zoom=(1.0, 1.12)),
                      Foto(ESKI_DIS, odak=(0.5, 0.45), zoom=(1.0, 1.12), kel='başkenti'),
                      Foto(ESKI_IC, odak=(0.5, 0.5), zoom=(1.0, 1.12), kel='Fatih')],
              sayi=Sayi(yazi='1453', etiket='yılına kadar başkent', kel='Fatih')),
        Vurus('İki. Selimiye’yi Mimar Sinan seksen yaşlarında yaptı, “ustalık eserim” dedi. Minareleri yetmiş bir metre!',
              baslik='Sinan’ın ustalık eseri',
              gorsel=[Foto(SELIMIYE, odak=(0.5, 0.4), zoom=(1.0, 1.12)),
                      Foto(SINAN, odak=(0.3, 0.3), zoom=(1.0, 1.12), kel='Sinan'),
                      Foto(SELIMIYE_IC, odak=(0.5, 0.35), zoom=(1.0, 1.12), kel='“ustalık'),
                      Foto(MINARE, odak=(0.6, 0.3), zoom=(1.0, 1.12), kel='Minareleri')],
              sayi=Sayi(71, 'metre, dört minare', kel='yetmiş', sonek=' m')),
        Vurus('Üç. Edirne iki ülkeye komşu: Bulgaristan ve Yunanistan. '
              'Yunanistan’la kara sınırı olan tek ilimiz; sınırın çoğunu Meriç Nehri çiziyor.',
              baslik='İki ülkeye komşu',
              gorsel=[Foto(NEHIR, odak=(0.6, 0.5), zoom=(1.0, 1.12)),
                      Konum('Meriç Köprüsü', 41.6600, 26.5490, kel='Yunanistan’la'),
                      Foto(KOPRU, odak=(0.5, 0.45), zoom=(1.0, 1.12), kel='Meriç'),
                      Foto(KOPRU_YAN, odak=(0.45, 0.5), zoom=(1.0, 1.12), kel='çiziyor')],
              sayi=Sayi(2, 'Bulgaristan ve Yunanistan', kel='iki', sonek=' komşu')),
        Vurus('Ama asıl sürpriz sonda. Dört. Kırkpınar, Guinness’e göre hâlâ düzenlenen en eski spor yarışması. '
              'Bu yıl altı yüz altmış beşinci kez yapıldı!',
              baslik='Dünyanın en eski yarışması',
              gorsel=[Foto(HEYKEL, odak=(0.5, 0.35), zoom=(1.0, 1.12)),
                      Konum('Kırkpınar Er Meydanı', 41.6893, 26.5573, kel='Guinness'),
                      Foto(ARENA, odak=(0.4, 0.5), zoom=(1.0, 1.12), kel='spor'),
                      Foto(HAVADAN, odak=(0.45, 0.8), zoom=(1.3, 1.45), kel='altı')],
              sayi=Sayi(665, 'kez düzenlendi (2026)', kel='altı', sonek='.')),
        Vurus('Ve beş. İkinci Bayezid’in darüşşifasında hastalar su sesi, çiçek kokusu ve müzikle tedavi edilirdi. '
              'Evliya Çelebi’ye göre on kişilik saz heyeti, haftada üç gün çalardı.',
              baslik='Müzikle tedavi',
              gorsel=[Konum('II. Bayezid Külliyesi', 41.6857, 26.5486),
                      Foto(SIFAHANE, odak=(0.5, 0.72), zoom=(1.0, 1.12), kel='su'),
                      Foto(AVLU, odak=(0.5, 0.5), zoom=(1.0, 1.12), kel='müzikle'),
                      Foto(HEKIM, odak=(0.45, 0.45), zoom=(1.0, 1.12), kel='Evliya'),
                      Foto(SIFAHANE, odak=(0.3, 0.6), zoom=(1.3, 1.4), kel='haftada')],
              sayi=Sayi(10, 'kişilik saz heyeti, haftada 3 gün', kel='on')),
        Vurus('Edirneli bir arkadaşına gönder, bakalım biliyor mu? Yarın plaka yirmi üç: Elazığ.',
              kapanis=True,
              gorsel=[Foto(GECE, odak=(0.45, 0.68), zoom=(1.0, 1.1))]),
    ],
    aciklama='''Edirne’de 500 yıl önce hastalar müzikle tedavi ediliyordu! 🎶 Plaka 22: Edirne!

1️⃣ İstanbul’un fethinden önce Osmanlı’nın başkenti Edirne’ydi. Şehrin Osmanlılara geçiş tarihi tartışmalı (en çok kabul gören 1361). Fatih Sultan Mehmed, İstanbul seferini 1452–53 kışında Edirne’de hazırladı; 1453’ten sonra başkent İstanbul oldu.
2️⃣ Selimiye Camii’ni Mimar Sinan 1568–1575 yılları arasında, 80 yaşlarındayken yaptı ve “ustalık eserim” dedi. Dört minaresi yaklaşık 70,89 metre, her birinde üç şerefe var. Cami ve külliyesi 2011’den beri UNESCO Dünya Mirası Listesi’nde.
3️⃣ Edirne hem Bulgaristan’a hem Yunanistan’a komşu. Yunanistan’la kara sınırı olan tek il Edirne; bu sınırın büyük kısmını Meriç Nehri çiziyor.
4️⃣ Guinness Dünya Rekorları’na göre Kırkpınar Yağlı Güreşleri, 14. yüzyılın ortasından beri düzenlenen ve hâlâ süren en eski spor yarışması. 2026’da 665. kez Sarayiçi Er Meydanı’nda yapıldı.
5️⃣ Mimar Hayreddin’in 1484–1488’de yaptığı II. Bayezid Külliyesi’nin darüşşifasında (hastane) ruh hastaları da dahil hastalar su sesi, çiçek kokuları ve müzikle tedavi edilirdi. Evliya Çelebi’ye göre hanende ve sazendelerden oluşan 10 kişilik bir heyet, haftada 3 gün hastalara konser verirdi. Bugün burası Trakya Üniversitesi Sağlık Müzesi; 2004’te Avrupa Konseyi Müze Ödülü’nü aldı.

Edirneli bir arkadaşına gönder 📤
Yarın: Plaka 23 Elazığ. Takip et: @hertelden.60snbilgi''',
    etiketler=['#edirne', '#selimiye', '#plakaplakatürkiye', '#türkiye', '#hertelden'],
    ilk_yorum='Müzikle tedaviyi duymuş muydun? Edirne’de en sevdiğin yer neresi?',
)
