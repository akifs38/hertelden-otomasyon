"""ŞABLON: yeni bölüm böyle yazılır. Kopyalayıp bolumler/ içine YYYY-AA-GG_SSDD_kimlik.py adıyla koy.

KANCA KURALLARI (izleyici ilk 2-3 saniyede kalır ya da gider):
1. 1. satır soru ya da şok cümlesiyle başlar, plaka sonra gelir:
   "Nuh’un Gemisi bu dağda mı? Plaka sıfır dört: Ağrı!"  (YANLIŞ: "Plaka sıfır dört: Ağrı! ...")
2. 0. saniyede ekranda: kısa, büyük kanca yazısı (2 satır, 2-4 kelime/satır) + en güçlü görsel.
   Görselin t0'ı negatif olur (soluk başlamasın). Plaka, "Plaka" kelimesi söylenince küçük çıkar.
3. Kanca sorusunun cevabı videonun içinde verilir (izleyici cevap için kalır).
4. En fazla 6 sahne: kanca + 4 bilgi + kapanış. Hedef süre 30-35 sn.
5. Her sahnede görsel sesteki kelimeyle birlikte değişir: T.kel(i, 'kelime').
6. Sayılar yazıyla yazılır (seslendirme doğru okusun). Emin olunmayan bilgi "rivayete göre / bir araştırmaya göre" ile.
7. Ses: ses='Puck', hiz=1.12 (eski kayıtların temposu). En fazla 5 hashtag.
"""
from kit import *

BOLUM = dict(
    kimlik='ornek_kapadokya',
    zaman='2030-01-01 12:30',
    baslik='Kapadokya’nın peribacaları',
    ses='Puck',
    hiz=1.12,
    satirlar=[
        'Bu kayaların şapkası neden düşmüyor? Kapadokya’nın peribacaları!',
        'Milyonlarca yıl önce yanardağlar bölgeyi kalın bir kül tabakasıyla kapladı.',
        'Yağmur ve rüzgâr yumuşak tüfü aşındırdı, sert kayalar şapka gibi tepede kaldı.',
        'Sence en güzel peribacası hangi vadide? Yorumlara yaz, takip etmeyi unutma!',
    ],
    ek={2: 0.8},
    aciklama='''Bu kayaların şapkası neden düşmüyor? 🏜️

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
        # Kanca: 0. saniyede soru + görsel. İl bölümlerinde plaka için kanca_scene(...) kullan:
        # kanca_scene(d[0], mountain_dyn(peak=780, cy=1360, t0=-0.3), ['NUH’UN GEMİSİ', '*BU DAĞDA MI?*'],
        #             ac, '04', 'AĞRI', T.kel(0, 'Plaka'))
        Scene(d[0], [E('\U0001F3DC', 980, 300, -0.3, idle='float'),
                     A(['ŞAPKASI NEDEN', '*DÜŞMÜYOR?*'], 490, -0.2, 116, ac, sfx='whoosh')]),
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
