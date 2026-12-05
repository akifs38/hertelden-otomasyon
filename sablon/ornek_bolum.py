"""ŞABLON: yeni bölüm böyle yazılır. Kopyalayıp bolumler/ içine YYYY-AA-GG_SSDD_kimlik.py adıyla koy.

Kurallar:
- satirlar: seslendirilecek cümleler. Her satır = bir sahne. Sayıları yazıyla yaz (sesin doğru okuması için).
- zaman: 'YYYY-AA-GG SS:DD' (Türkiye saati). Yayın akışı 12:30 ve 20:30'da çalışır.
- ek: {sahne_no: saniye} görselin uzun sürdüğü sahnelere ekstra süre.
- kur(T): sahneleri döndürür. T.kel(i, 'kelime') = i. satırda o kelimenin söylendiği an.
- En fazla 5 hashtag, açıklama en fazla 2200 karakter.
"""
from kit import *

BOLUM = dict(
    kimlik='ornek_kapadokya',
    zaman='2030-01-01 12:30',
    baslik='Kapadokya’nın peribacaları',
    satirlar=[
        'Kapadokya’daki peribacaları nasıl oluştu, biliyor musun?',
        'Milyonlarca yıl önce yanardağlar bölgeyi kalın bir kül tabakasıyla kapladı.',
        'Yağmur ve rüzgâr yumuşak tüfü aşındırdı, sert kayalar şapka gibi tepede kaldı.',
        'Sence en güzel peribacası hangi vadide? Yorumlara yaz, takip etmeyi unutma!',
    ],
    ek={2: 0.8},
    aciklama='''Kapadokya’nın peribacaları nasıl oluştu? 🏜️

🌋 Yanardağ külleri tüf denen yumuşak bir kaya oluşturdu.
💨 Yağmur ve rüzgâr yumuşak kısmı aşındırdı, sert kayalar şapka gibi tepede kaldı.

Takip et: @hertelden.60snbilgi''',
    etiketler=['#kapadokya', '#peribacaları', '#türkiye', '#ilginçbilgiler', '#hertelden'],
    ilk_yorum='Kapadokya’ya gidenler, en sevdiğiniz vadi hangisi?',
)


def kur(T):
    ac = '#FF9F5A'
    d = T.d
    s = [
        Scene(d[0], [chip('DOĞA HARİKALARI', ac, 400, -0.3),
                     A(['PERİBACALARI', '*NASIL*', 'OLUŞTU?'], 900, -0.1, 128, ac),
                     E('\U0001F3DC', 1260, 120, T.kel(0, 'biliyor'), sfx='pop')]),
        Scene(d[1], [E('\U0001F30B', 640, 200, 0.0, sfx='pop'),
                     B(['Yanardağ külleri', 'bölgeyi *kapladı*'], 1000, T.kel(1, 'yanardağlar'), 60, ac),
                     counter(lambda v: f'~{int(v)} milyon yıl', 10, 1250, T.kel(1, 'Milyonlarca'), 1.0, 90, ac, sfx='ding')]),
        Scene(d[2], [B('Yumuşak tüf aşındı…', 520, T.kel(2, 'Yağmur'), 58),
                     B(['…sert kaya', '*şapka gibi* kaldı'], 1000, T.kel(2, 'sert'), 64, ac, sfx='ding')]),
        Scene(d[3], [B(['En güzel peribacası', 'hangi vadide?'], 620, 0.0, 62, ac),
                     B('*Yorumlara yaz!*', 900, T.kel(3, 'Yorumlara'), 60, ac),
                     El(follow_btn(), 540, 1150, T.kel(3, 'takip'), 'pop', idle='pulse', sfx='pop')]),
    ]
    return Video(BOLUM['kimlik'], 'Kapadokya', ('#1A0E08', '#4A2410'), ('#FF8C42', '#C2724F', '#FFD27A'), ac, s,
                 {'bpm': 96, 'chords': [[50, 53, 57], [48, 52, 55], [46, 50, 53], [45, 48, 52]]})
