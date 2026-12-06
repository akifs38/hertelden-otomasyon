from kit import *

BOLUM = dict(
    kimlik='il05_amasya',
    zaman='2026-12-07 20:30',
    baslik='05 Amasya: Kayalara oyulmuş kral mezarları',
    ses='Zephyr',
    hiz=1.12,
    satirlar=[
        'Plaka sıfır beş: Amasya! Kralların mezarları burada kayalara oyulmuş.',
        'Harşena Dağı’nın yamaçlarında Pontus krallarına ait yirmi bir kaya mezarı var. En büyüğü on beş metre yüksekliğinde.',
        'Coğrafyanın babası sayılan Strabon da Amasya’da doğdu.',
        'Osmanlı şehzadeleri burada yönetmeyi öğrendi. Bu yüzden Amasya’ya Şehzadeler Şehri denir.',
        'Bin dokuz yüz on dokuzda Amasya Genelgesi burada yayımlandı: Milletin istiklalini yine milletin azim ve kararı kurtaracaktır.',
        'Coğrafi işaretli misket elması da meşhur: bir yüzü kırmızı, bir yüzü yeşil!',
        'Sıradaki il: sıfır altı, Ankara. Senin ilin kaçıncı sırada? Yorumlara yaz!',
    ],
    ek={1: 0.6, 4: 1.0},
    aciklama='''Plaka 05: Amasya! Kralların mezarları burada kayalara oyulmuş ⛰️

👑 Harşena Dağı’nın yamaçlarında Pontus krallarına ait 21 kaya mezarı var; en büyüğü 15 metre yüksekliğinde.
🗺️ Coğrafyanın babası sayılan Strabon Amasya’da doğdu.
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
        hook_scene(d[0], '05', 'AMASYA', ['KRAL MEZARLARI', '*KAYALARA*', 'OYULMUŞ!'], ac,
                   sub='Plaka 05 • Yeşilırmak', t_sub=T.kel(0, 'Kralların')),
        Scene(d[1], [B('Harşena Dağı', 400, 0.0, 58, ac), tombs_dyn(ac, t_measure=T.kel(1, 'En büyüğü')),
                     counter(lambda v: f'{int(round(v))} KAYA MEZARI', 21, 1350, T.kel(1, 'yirmi bir'), 1.0, 84, ac, sfx='ding')]),
        Scene(d[2], [chip('ANTİK ÇAĞ', ac, 400, 0.0), E('\U0001F5FA', 700, 250, 0.1, sfx='pop'),
                     A(['COĞRAFYANIN', '*BABASI*'], 1080, T.kel(2, 'Coğrafyanın'), 110, ac),
                     M('Strabon • MÖ 64/63, Amasya', 1300, T.kel(2, 'Strabon'), 40)]),
        Scene(d[3], [B(['Osmanlı şehzadeleri', 'burada *yönetmeyi öğrendi*'], 440, 0.0, 52, ac),
                     E('\U0001F451', 770, 240, 0.4, sfx='pop'),
                     A(['ŞEHZADELER', '*ŞEHRİ*'], 1180, T.kel(3, 'Şehzadeler Şehri'), 120, ac, sfx='ding')]),
        Scene(d[4], [chip('22 HAZİRAN 1919', ac, 400, 0.0), paper_dyn(ac, T.kel(4, 'burada'), 540, 760),
                     B(['“Milletin istiklalini yine', 'milletin azim ve kararı', '*kurtaracaktır.*”'], 1250, T.kel(4, 'Milletin'), 46, ac),
                     M('Amasya Genelgesi', 1420, 0.6, 36)]),
        Scene(d[5], [A(['MİSKET', '*ELMASI*'], 530, 0.0, 120, ac), apple_dyn(540, 930, 170, 0.3),
                     B(['Bir yüzü kırmızı,', 'bir yüzü *yeşil!*'], 1250, T.kel(5, 'bir yüzü'), 56, '#8BD450'),
                     chip('COĞRAFİ İŞARET', ac, 1420, 0.6)]),
        series_cta(d[6], 5, '06', 'ANKARA', ac, T.kel(6, 'Senin'), T.kel(6, 'Yorumlara')),
    ]
    return Video(BOLUM['kimlik'], 'Amasya', ('#0E0A08', '#3A2416'), ('#FF8A65', '#E0B060', '#5FB0A0'), ac, s,
                 {'bpm': 92, 'chords': [[52, 55, 59], [48, 52, 55], [50, 53, 57], [47, 50, 54]]})
