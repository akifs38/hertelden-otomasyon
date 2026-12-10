from belgesel import *

# Fotoğraflar: Wikimedia Commons (lisans ve yazar açıklamaya otomatik eklenir)
KANCA = 'File:Didyma Temple two-columns 20240927 122938.jpg'
ZINCIRLI = 'File:Zincirli Han in Aydın, Türkei.jpg'
INCIR_AGAC = 'File:Ripe fig fruit on tree (Ficus Carica) in Southern France.JPG'
INCIR_KESIK = 'File:Fig (Ficus carica) fruit halved.jpg'
KURU_INCIR = 'File:Dried figs (2).jpg'
THALES = 'File:Arte romana, testa di talete di mileto, II sec..JPG'
MILET1 = 'File:Miletus - Ancient Greek theatre 02.jpg'
MENDERES = 'File:Büyük Menderes Nehri.jpg'
OVA = 'File:Vue sur la plaine alluviale du Méandre.JPG'
MOTIF = 'File:Meander frieze pattern on Skoufou Street (Plaka) on June 28, 2022.jpg'
TETRA = 'File:Tetrapilón - Afrodisias - 02.jpg'
MUZE = 'File:Aphrodisias Archaeological Museum.jpg'
SEBAST = 'File:Aphrodisias - Sebasteion.jpg'
SUTUN = 'File:Temple of Apollo, Didyma - Columns 01.jpg'
TAPINAK = 'File:Temple of Apollo, Didyma 01.jpg'
KAIDE = 'File:Didyma Temple of Apollo unfinished column base.jpg'
KUSADASI = 'File:Kuşadası Overlook.jpg'

BOLUM = dict(
    kimlik='il09_aydin',
    zaman='2026-12-12 18:00',
    baslik='09 Aydın: Hiç bitmeyen tapınak',
    bicim='belgesel',
    ses='Puck',
    hiz=1.08,
    stil='',
    plaka='09',
    il='Aydın',
    renk='#C9A0FF',
    sonraki=('10', 'Balıkesir'),
    vuruslar=[
        Vurus('Yüzyıllarca inşa edilen ama hiç bitmeyen tapınak nerede? Cevabı videonun sonunda.',
              kanca=['HİÇ BİTMEYEN', '*TAPINAK NEREDE?*'],
              gorsel=[Foto(KANCA, odak=(0.5, 0.35), zoom=(1.0, 1.12))]),
        Vurus('Plaka sıfır dokuz: Aydın. İşte bilmediğin beş şey.',
              harita=True,
              gorsel=[Foto(ZINCIRLI, odak=(0.5, 0.5), zoom=(1.0, 1.1), kel='İşte')]),
        Vurus('Bir. Türkiye incir üretiminde dünya birincisi. Türkiye’deki incirin yarıdan fazlası da Aydın’dan çıkıyor.',
              baslik='İncirin başkenti',
              gorsel=[Foto(INCIR_AGAC, odak=(0.45, 0.5), zoom=(1.0, 1.12)),
                      Foto(INCIR_KESIK, odak=(0.5, 0.45), kel='dünya'),
                      Foto(KURU_INCIR, odak=(0.5, 0.5), zoom=(1.0, 1.15), kel='yarıdan')],
              sayi=Sayi(57, 'Türkiye’deki incir üretiminin', kel='yarıdan', onek='%')),
        Vurus('İki. Batı’nın ilk filozofu sayılan Thales, Milet’te yaşadı. '
              'Rivayete göre bir güneş tutulmasını önceden bildi.',
              baslik='İlk filozofun şehri',
              gorsel=[Foto(THALES, odak=(0.5, 0.4), zoom=(1.0, 1.1)),
                      Konum('Milet', 37.5306, 27.2783, kel='Thales'),
                      Foto(MILET1, odak=(0.5, 0.55), kel='Rivayete')],
              sayi=Sayi(yazi='MÖ 585', etiket='Herodot’a göre tutulma yılı', kel='güneş')),
        Vurus('Üç. Büyük Menderes öyle kıvrıla kıvrıla akar ki, İngilizcede ırmak kıvrımına '
              'onun antik adından meander denir.',
              baslik='İngilizceye kelime veren nehir',
              gorsel=[Foto(MENDERES, bant=True),
                      Foto(OVA, odak=(0.6, 0.6), zoom=(1.0, 1.12), kel='İngilizcede'),
                      Foto(MOTIF, odak=(0.5, 0.5), kel='onun')],
              sayi=Sayi(yazi='MEANDER', etiket='İngilizcede “ırmak kıvrımı”', kel='meander')),
        Vurus('Ama asıl sürpriz sonda. Dört. Afrodisias, antik çağda heykel okuluyla ünlüydü. '
              'İki bin on yedide UNESCO Dünya Mirası oldu.',
              baslik='Heykeltıraşlar kenti',
              gorsel=[Foto(TETRA, odak=(0.5, 0.45), zoom=(1.0, 1.12)),
                      Konum('Afrodisias', 37.7086, 28.7239, kel='Afrodisias'),
                      Foto(MUZE, odak=(0.5, 0.5), kel='heykel'),
                      Foto(SEBAST, odak=(0.35, 0.5), kel='UNESCO')],
              sayi=Sayi(yazi='2017', etiket='UNESCO Dünya Mirası', kel='İki bin')),
        Vurus('Ve beş. Didim’deki Apollon Tapınağı’nın sütunları yaklaşık yirmi metre. '
              'Antik çağın en büyük tapınaklarından biriydi. Yüzyıllarca inşa edildi, ama hiç bitmedi.',
              baslik='Hiç bitmeyen tapınak',
              gorsel=[Konum('Didim', 37.3850, 27.2564),
                      Foto(SUTUN, odak=(0.5, 0.4), zoom=(1.0, 1.12), kel='sütunları'),
                      Foto(TAPINAK, odak=(0.5, 0.5), kel='Antik'),
                      Foto(KAIDE, odak=(0.5, 0.55), zoom=(1.0, 1.15), kel='Yüzyıllarca')],
              sayi=Sayi(yazi='~20 m', etiket='sütun yüksekliği', kel='yirmi')),
        Vurus('Aydınlı bir arkadaşına gönder, bakalım biliyor mu? Yarın plaka on: Balıkesir.',
              kapanis=True,
              gorsel=[Foto(KUSADASI, odak=(0.5, 0.5), zoom=(1.0, 1.1))]),
    ],
    aciklama='''Yüzyıllarca inşa edilen ama hiç bitmeyen tapınak nerede? 🏛️ Plaka 09: Aydın!

1️⃣ Türkiye incir üretiminde dünya birincisi. Türkiye’deki incir üretiminin yaklaşık %57’si Aydın’dan.
2️⃣ Batı’nın ilk filozofu sayılan Thales, Milet’te yaşadı. Herodot’a göre MÖ 585’teki güneş tutulmasını önceden bildi.
3️⃣ Büyük Menderes’in antik adı Maiandros. Öyle kıvrıla kıvrıla akar ki İngilizcede ırmak kıvrımına “meander” denir.
4️⃣ Afrodisias antik çağda heykel okuluyla ünlüydü; 2017’den beri UNESCO Dünya Mirası.
5️⃣ Didim’deki Apollon Tapınağı’nın sütunları yaklaşık 20 metre. Antik çağın en büyük tapınaklarından biriydi; inşaatı yüzyıllarca sürdü ama hiç tamamlanmadı.

Aydınlı bir arkadaşına gönder, bakalım biliyor mu? 📤
Yarın: Plaka 10 Balıkesir. Takip et: @hertelden.60snbilgi''',
    etiketler=['#aydın', '#didim', '#plakaplakatürkiye', '#türkiye', '#hertelden'],
    ilk_yorum='Aydın denince aklına ilk ne geliyor: incir mi, Didim mi, Kuşadası mı?',
)
