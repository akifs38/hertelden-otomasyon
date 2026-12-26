from belgesel import *

# Fotoğraflar: Wikimedia Commons (lisans ve yazar açıklamaya otomatik eklenir)
# Kaynaklar: Nasreddin Hoca: Kültür ve Turizm Bakanlığı, ktb.gov.tr/EN-119437 ("b. 1208, Hortu village / Sivrihisar /
#   Eskişehir – d. 1284, Akşehir / Konya"; babasının yerine Hortu'da imam oldu, "settled in Akşehir (1237)") ve
#   ktb.gov.tr/EN-117878 ("He was born in the district of Hortu, in Sivrihisar, and died in Akşehir"). Wikipedia
#   "Nasrettinhoca, Sivrihisar": yerleşimin eski adı Hortu; başka iddialar da var (ör. Akşehir), o yüzden seste
#   "Kültür Bakanlığı'na göre".
#   Lületaşı: Para Dergi 28.7.2025 "Bir beyaz altın hikâyesi" ("çıkarıldığı zaman çok yumuşak", "Kuru iken suda yüzecek
#   kadar hafiftir", Almanca adı Meerschaum = deniz köpüğü, coğrafi işaretle "Eskişehir Lületaşı", en çok pipo);
#   Taligil & Ahn 2011, Uluslararası Sosyal Araştırmalar Dergisi 4/16 (kuruduğunda yüzebilir; ham ihracat 1972'de
#   yasaklandı; Türkiye dünya rezervinin ~%70'i). %70 Türkiye'nin payı olduğu için seste yok.
#   Midas Anıtı: KTB ("7th century B.C.", Frig dönemi); Wikipedia "Yazılı, Han" (Eskişehir, Han ilçesi; yazıtta
#   "MIDAI"; nişte Matar/Kibele); turkisharchaeonews (cephe kenarı 16 m), Livius ("almost eighteen meters").
#   Yükseklik kaynaklarda 16–18 m, o yüzden seste "on altı metreyi aşan".
#   Devrim: Wikipedia "Devrim (automobile)" (1961, Eskişehir Demiryolu Fabrikası / TÜLOMSAŞ, 4 prototip, biri
#   duruyor); CNN Türk 14.1.2019 ve Ensonhaber 4.7.2021 (Devrim Otomobili Müzesi, Eskişehir, 3 Mart 2018'de açıldı).
#   Yapım süresi kaynaklarda 130 gün / 4,5 ay, o yüzden kullanılmadı.
#   Sivrihisar Ulu Camii: Wikipedia "Grand Mosque of Sivrihisar" ("The roof is carried by 67 wooden columns"; 1231–32,
#   UNESCO 2023); TRT Haber 22.9.2023 (Riyad'daki 45. oturumda "Anadolu'nun Orta Çağ Dönemi Ahşap Direkli ve Kirişli
#   Camileri" adıyla beş cami: Sivrihisar, Afyon Ulu Cami, Ahi Şerafettin, Eşrefoğlu, Mahmut Bey).
HOCA_AK = 'File:Turkey-1424 (2215838801) (2).jpg'
HOCA_AK2 = 'File:The statue of Nasreddin 1.jpg'
HOCA_TABELA = 'File:The statue of Nasreddin and Akşehir city sign.jpg'
HOCA_ES = 'File:Nasreddin Hodja 02.jpg'
HOCA_ES2 = 'File:Nasreddin Hodja 01.jpg'
PORSUK = 'File:Eskişehir Porsuk Çayı.jpg'
ADALAR = 'File:Eskişehir, Adalar nehri edited.jpg'
ODUN = 'File:Odunpazarı, Eskişehir, Turkey 12.jpg'
LULE_HAM = 'File:Eskişehir Meerschaum Museum in 2012 1658.jpg'
LULE_KURT = 'File:Eskisehir Meerschaum Museum in 2012 1668.jpg'
LULE_YUZ = 'File:Eskişehir Meerschaum Museum in 2012 1650.jpg'
LULE_PIPO = 'File:Eskisehir Meerschaum Museum in 2012 1665.jpg'
MIDAS = 'File:Midas Monument, Yazılıkaya.jpg'
MIDAS_KOY = 'File:Midas Monument Seen from the Yazili village.jpg'
DEVRIM = 'File:Devrim car in Eskişehir.jpg'
DEVRIM_ON = 'File:Odunpazarı, Eskişehir, Turkey 15.jpg'
CAMI_IC = 'File:Sivrihisar Ulu Camii 2047.jpg'
CAMI_DIS = 'File:Sivrihisar Ulu Camii 2041.jpg'

BOLUM = dict(
    kimlik='il26_eskisehir',
    zaman='2026-12-29 12:00',
    baslik='26 Eskişehir: Nasreddin Hoca nerede doğdu?',
    bicim='belgesel',
    ses='Puck',
    hiz=1.08,
    stil='',
    plaka='26',
    il='Eskişehir',
    renk='#F59E0B',
    sonraki=('27', 'Gaziantep'),
    vuruslar=[
        Vurus('Nasreddin Hoca’yı herkes Akşehirli bilir. Peki nerede doğdu? Cevabı videonun sonunda.',
              kanca=['NASREDDİN HOCA', '*AKŞEHİRLİ Mİ?*'],
              gorsel=[Foto(HOCA_AK, odak=(0.5, 0.3), zoom=(1.0, 1.12)),
                      Foto(HOCA_AK2, odak=(0.5, 0.3), zoom=(1.05, 1.18), kel='Peki')]),
        Vurus('Plaka yirmi altı: Eskişehir. İşte bilmediğin beş şey.',
              harita=True,
              gorsel=[Foto(PORSUK, odak=(0.45, 0.5), zoom=(1.0, 1.1), kel='İşte')]),
        Vurus('Bir. Lületaşı ocaktan yumuşacık çıkar, kuruyunca suda yüzecek kadar hafifler. '
              'Almanlar ona deniz köpüğü der.',
              baslik='Suda yüzen taş',
              gorsel=[Foto(LULE_HAM, odak=(0.5, 0.45), zoom=(1.0, 1.12)),
                      Foto(LULE_KURT, odak=(0.5, 0.35), zoom=(1.0, 1.12), kel='kuruyunca'),
                      Foto(LULE_YUZ, odak=(0.5, 0.45), zoom=(1.0, 1.12), kel='hafifler'),
                      Foto(LULE_PIPO, odak=(0.5, 0.45), zoom=(1.0, 1.12), kel='deniz')],
              sayi=Sayi(yazi='MEERSCHAUM', etiket='Almanca: “deniz köpüğü”', kel='Almanlar')),
        Vurus('İki. Yazılıkaya’da kayaya oyulmuş, on altı metreyi aşan dev bir cephe var: Midas Anıtı. '
              'Yaklaşık iki bin yedi yüz yıllık.',
              baslik='Kayadaki dev cephe',
              gorsel=[Konum('Yazılıkaya', 39.2003, 30.7138),
                      Foto(MIDAS, odak=(0.5, 0.5), zoom=(1.0, 1.1), kel='oyulmuş'),
                      Foto(MIDAS, odak=(0.5, 0.62), zoom=(1.2, 1.32), kel='Midas'),
                      Foto(MIDAS_KOY, odak=(0.55, 0.5), zoom=(1.0, 1.12), kel='Yaklaşık')],
              sayi=Sayi(yazi='~2.700 YIL', etiket='Frig dönemi, MÖ 7. yüzyıl', kel='Yaklaşık')),
        Vurus('Üç. Türkiye’nin ilk yerli otomobili Devrim, bin dokuz yüz altmış birde Eskişehir’de yapıldı. '
              'Bugün orada, kendi müzesinde.',
              baslik='İlk yerli otomobil',
              gorsel=[Foto(DEVRIM_ON, odak=(0.7, 0.55), zoom=(1.0, 1.12)),
                      Foto(DEVRIM, odak=(0.5, 0.72), zoom=(1.2, 1.3), kel='bin'),
                      Foto(DEVRIM, odak=(0.5, 0.5), zoom=(1.0, 1.08), kel='Bugün')],
              sayi=Sayi(yazi='1961', etiket='4 prototip yapıldı', kel='bin')),
        Vurus('Ama asıl sürpriz sonda. Dört. Sivrihisar Ulu Camii’nin çatısını altmış yedi ahşap direk taşıyor. '
              'Artık UNESCO Dünya Mirası.',
              baslik='67 ahşap direk',
              gorsel=[Foto(ADALAR, odak=(0.5, 0.4), zoom=(1.0, 1.12)),
                      Konum('Sivrihisar', 39.4508, 31.5378, kel='Sivrihisar'),
                      Foto(CAMI_IC, odak=(0.5, 0.5), zoom=(1.0, 1.12), kel='altmış'),
                      Foto(CAMI_DIS, odak=(0.45, 0.55), zoom=(1.0, 1.1), kel='UNESCO')],
              sayi=Sayi(67, 'ahşap direk', kel='altmış')),
        Vurus('Ve beş. Kültür Bakanlığı’na göre Nasreddin Hoca, Sivrihisar’ın Hortu köyünde doğdu, '
              'Akşehir’e sonra yerleşti. Köyün bugünkü adı: Nasrettinhoca!',
              baslik='Hoca’nın doğduğu yer',
              gorsel=[Foto(HOCA_ES2, odak=(0.55, 0.4), zoom=(1.0, 1.12)),
                      Foto(HOCA_ES, odak=(0.5, 0.35), zoom=(1.0, 1.12), kel='Hortu'),
                      Foto(HOCA_TABELA, odak=(0.5, 0.5), zoom=(1.0, 1.1), kel='Akşehir’e'),
                      Foto(HOCA_ES, odak=(0.5, 0.22), zoom=(1.25, 1.38), kel='Köyün')],
              sayi=Sayi(yazi='1208', etiket='Hortu, Sivrihisar', kel='Hortu')),
        Vurus('Eskişehirli bir arkadaşına gönder, bakalım biliyor mu? Yarın plaka yirmi yedi: Gaziantep.',
              kapanis=True,
              gorsel=[Foto(ODUN, odak=(0.45, 0.5), zoom=(1.0, 1.1))]),
    ],
    aciklama='''Nasreddin Hoca’yı herkes Akşehirli bilir. Peki nerede doğdu? 🤔 Plaka 26: Eskişehir!

1️⃣ Lületaşı ocaktan çıkarıldığında çok yumuşak ve kolay işleniyor; kuruyunca suda yüzecek kadar hafifliyor. Almanca adı “Meerschaum”, yani deniz köpüğü. “Eskişehir Lületaşı” coğrafi işaretli; en çok pipo yapımında kullanılıyor.
2️⃣ Han ilçesindeki Yazılıkaya’da kayaya oyulmuş, 16 metreyi aşan bir Frig cephesi var: Midas Anıtı. MÖ 7. yüzyıldan, yani yaklaşık 2.700 yıllık. Yazıtında “Midai” sözcüğü geçiyor.
3️⃣ Türkiye’nin ilk yerli otomobili Devrim, 1961’de Eskişehir’deki demiryolu fabrikasında yapıldı. Dört prototipten biri bugün Eskişehir’deki Devrim Otomobili Müzesi’nde sergileniyor.
4️⃣ 1231-32’de yapılan Sivrihisar Ulu Camii’nin çatısını 67 ahşap direk taşıyor. Cami, Anadolu’daki dört ahşap direkli camiyle birlikte 2023’te UNESCO Dünya Mirası Listesi’ne girdi.
5️⃣ Kültür ve Turizm Bakanlığı’na göre Nasreddin Hoca 1208’de Sivrihisar’ın Hortu köyünde doğdu, 1237’de Akşehir’e yerleşti ve 1284’te orada vefat etti. Hortu’nun bugünkü adı: Nasrettinhoca! 😄

Eskişehirli bir arkadaşına gönder 📤
Yarın: Plaka 27 Gaziantep. Takip et: @hertelden.60snbilgi''',
    etiketler=['#eskişehir', '#nasreddinhoca', '#plakaplakatürkiye', '#türkiye', '#hertelden'],
    ilk_yorum='Eskişehir’de en sevdiğin yer neresi? Odunpazarı mı, Porsuk mu?',
)
