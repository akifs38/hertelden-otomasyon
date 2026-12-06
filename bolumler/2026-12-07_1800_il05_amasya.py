from kit import *

BOLUM = dict(
    kimlik='il05_amasya',
    zaman='2026-12-07 18:00',
    baslik='05 Amasya: Kayalara oyulmuş kral mezarları',
    ses='Zephyr',
    hiz=1.12,
    satirlar=[
        'Bu kayalara krallar gömüldü! Plaka sıfır beş: Amasya!',
        'Harşena Dağı’nda Pontus krallarına ait yirmi bir kaya mezarı var. En büyüğü on beş metre.',
        'Osmanlı şehzadeleri burada yönetmeyi öğrendi. Bu yüzden adı Şehzadeler Şehri.',
        'Amasya Genelgesi de burada yayımlandı: Milletin istiklalini yine milletin azim ve kararı kurtaracaktır.',
        'Misket elmasının bir yüzü kırmızı, bir yüzü yeşil!',
        'Sıradaki il Ankara. Senin ilin kaçıncı sırada? Yorumlara yaz!',
    ],
    ek={1: 0.4, 3: 0.8},
    aciklama='''Bu kayalara krallar gömüldü! 👑 Plaka 05: Amasya!

⛰️ Harşena Dağı’nda Pontus krallarına ait 21 kaya mezarı var; en büyüğü 15 metre yüksekliğinde.
🏰 Osmanlı şehzadeleri burada yönetmeyi öğrendi; Amasya’ya bu yüzden “Şehzadeler Şehri” denir.
📜 22 Haziran 1919’da Amasya Genelgesi burada yayımlandı: “Milletin istiklalini yine milletin azim ve kararı kurtaracaktır.”
🍎 Coğrafi işaretli Amasya misket elmasının bir yüzü kırmızı, bir yüzü yeşil.

Sıradaki il: 06 Ankara. Senin ilin kaçıncı sırada? Yorumlara yaz 👇
Takip et: @hertelden.60snbilgi''',
    etiketler=['#amasya', '#şehzadelerşehri', '#plakaplakatürkiye', '#türkiye', '#hertelden'],
    ilk_yorum='Amasya’da Yeşilırmak kenarında akşam yürüyüşü yapan var mı?',
)


def kur(T):
    ac = '#FF8A65'
    d = T.d
    s = [
        Scene(d[0], [tombs_dyn(ac, t_river=-1.0, t0=-0.3, oy=130),
                     A(['BU KAYALARA', '*KRALLAR GÖMÜLDÜ!*'], 480, -0.2, 104, ac, sfx='whoosh'),
                     El(plate('05', 'AMASYA', 500), 540, 1425, T.kel(0, 'Plaka'), 'pop', sfx='pop')]),
        Scene(d[1], [B('Harşena Dağı', 400, 0.0, 58, ac), tombs_dyn(ac, t_measure=T.kel(1, 'En büyüğü')),
                     counter(lambda v: f'{int(round(v))} KAYA MEZARI', 21, 1350, T.kel(1, 'yirmi bir'), 1.0, 84, ac, sfx='ding')]),
        Scene(d[2], [B(['Osmanlı şehzadeleri', 'burada *yönetmeyi öğrendi*'], 440, 0.0, 52, ac),
                     E('\U0001F451', 770, 240, 0.2, sfx='pop'),
                     A(['ŞEHZADELER', '*ŞEHRİ*'], 1180, T.kel(2, 'Şehzadeler Şehri'), 120, ac, sfx='ding')]),
        Scene(d[3], [chip('22 HAZİRAN 1919', ac, 400, 0.0), paper_dyn(ac, T.kel(3, 'burada'), 540, 760),
                     B(['“Milletin istiklalini yine', 'milletin azim ve kararı', '*kurtaracaktır.*”'], 1250, T.kel(3, 'Milletin'), 46, ac),
                     M('Amasya Genelgesi', 1420, 0.4, 36)]),
        Scene(d[4], [A(['MİSKET', '*ELMASI*'], 530, 0.0, 120, ac), apple_dyn(540, 930, 170, 0.2),
                     B(['Bir yüzü kırmızı,', 'bir yüzü *yeşil!*'], 1250, T.kel(4, 'bir yüzü'), 56, '#8BD450'),
                     chip('COĞRAFİ İŞARET', ac, 1420, 0.5)]),
        series_cta(d[5], 5, '06', 'ANKARA', ac, T.kel(5, 'Senin'), T.kel(5, 'Yorumlara')),
    ]
    return Video(BOLUM['kimlik'], 'Amasya', ('#0E0A08', '#3A2416'), ('#FF8A65', '#E0B060', '#5FB0A0'), ac, s,
                 {'bpm': 92, 'chords': [[52, 55, 59], [48, 52, 55], [50, 53, 57], [47, 50, 54]]})
