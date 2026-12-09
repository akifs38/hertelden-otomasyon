from kit import *

BOLUM = dict(
    kimlik='il09_aydin',
    zaman='2026-12-12 18:00',
    baslik='09 Aydın: İngilizceye kelime veren nehir',
    ses='Puck',
    hiz=1.12,
    satirlar=[
        'İngilizce bir kelime bu nehirden mi doğdu? Plaka sıfır dokuz: Aydın!',
        'Büyük Menderes öyle kıvrılarak akar ki, İngilizcede nehir kıvrımına meander denir.',
        'Batı’nın ilk filozofu Thales, Milet’te yaşadı. Rivayete göre güneş tutulmasını önceden bildi.',
        'Afrodisias antik kenti heykel okuluyla ünlüydü. Bugün UNESCO Dünya Mirası.',
        'Türkiye incir üretiminde dünya birincisi. Bunun yarısından fazlası Aydın’dan!',
        'Sıradaki il Balıkesir. Senin ilin kaçıncı sırada? Yorumlara yaz!',
    ],
    ek={},
    aciklama='''İngilizce bir kelime bu nehirden mi doğdu? 🌊 Plaka 09: Aydın!

〰️ Büyük Menderes’in antik adı Maiandros. Öyle kıvrıla kıvrıla akar ki İngilizcede nehir kıvrımına “meander” denir; coğrafyada biz de “menderes” deriz.
🌒 Batı’nın ilk filozofu sayılan Thales, Milet’te (bugünkü Didim) yaşadı. Rivayete göre MÖ 585’teki güneş tutulmasını önceden bildi.
🏛️ Adını Afrodit’ten alan Afrodisias antik kenti (Karacasu) heykel okuluyla ünlüydü; 2017’den beri UNESCO Dünya Mirası.
🟣 Türkiye incir üretiminde dünya birincisi. Türkiye’nin incir üretiminin yaklaşık %57’si Aydın’dan!

Sıradaki il: 10 Balıkesir. Senin ilin kaçıncı sırada? Yorumlara yaz 👇
Takip et: @hertelden.60snbilgi''',
    etiketler=['#aydın', '#büyükmenderes', '#plakaplakatürkiye', '#türkiye', '#hertelden'],
    ilk_yorum='Aydın denince aklına ilk ne geliyor: incir mi, Afrodisias mı, Kuşadası mı?',
)


def kur(T):
    ac = '#C9A0FF'
    d = T.d
    s = [
        kanca_scene(d[0], menderes_dyn(ac, None, top=770, bot=1290, t0=-0.3),
                    ['İNGİLİZCE KELİME', '*BU NEHİRDEN Mİ?*'], ac, '09', 'AYDIN', T.kel(0, 'Plaka')),
        Scene(d[1], [chip('BÜYÜK MENDERES', ac, 400, 0.0),
                     M('Antik adı: Maiandros', 485, 0.3, 42),
                     menderes_dyn(ac, T.kel(1, 'kıvrılarak') - 0.2, 1.8, top=600, bot=1110),
                     A('*MEANDER*', 1265, T.kel(1, 'meander'), 130, ac, sfx='ding'),
                     M('İngilizcede “nehir kıvrımı”', 1405, T.kel(1, 'meander') + 0.3, 40)]),
        Scene(d[2], [chip('MİLET • MÖ 6. YÜZYIL', ac, 400, 0.0),
                     B('Batı’nın ilk filozofu', 495, 0.1, 50),
                     A('*THALES*', 625, T.kel(2, 'Thales'), 120, ac, sfx='ding'),
                     tutulma_dyn(540, 1010, 160, T.kel(2, 'güneş'), T.kel(2, 'Rivayete') - 0.3),
                     M('Rivayete göre', 1300, T.kel(2, 'Rivayete'), 40),
                     B('Güneş tutulmasını *önceden bildi*', 1385, T.kel(2, 'önceden'), 48, ac)]),
        Scene(d[3], [chip('KARACASU', ac, 400, 0.0),
                     A('*AFRODİSİAS*', 515, T.kel(3, 'Afrodisias'), 110, ac),
                     tetrapylon_dyn(ac, 1170, 0.0, s=0.75),
                     B(['*Heykel okuluyla* ünlüydü'], 1285, T.kel(3, 'heykel'), 52, ac),
                     chip('UNESCO DÜNYA MİRASI • 2017', ac, 1400, T.kel(3, 'UNESCO'))]),
        Scene(d[4], [chip('TÜRKİYE • DÜNYADA 1.', ac, 400, 0.0),
                     incir_dyn(540, 730, 140, 0.1, T.kel(4, 'incir') + 0.3),
                     halka_dyn(ac, 57, 540, 1105, 140, 34, T.kel(4, 'yarısından')),
                     B(['İncirin *yarısından fazlası*', 'Aydın’dan!'], 1370, T.kel(4, 'yarısından'), 52, ac, sfx='ding')]),
        series_cta(d[5], 9, '10', 'BALIKESİR', ac, T.kel(5, 'Senin'), T.kel(5, 'Yorumlara')),
    ]
    return Video(BOLUM['kimlik'], 'Aydın', ('#120A1C', '#2A1A3E'), ('#8E5BD6', '#3FA3C9', '#FFB347'), ac, s,
                 {'bpm': 96, 'chords': [[53, 57, 60], [50, 53, 57], [55, 59, 62], [52, 55, 59]]})
