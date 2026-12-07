# Anadolu Efsaneleri — Şahmeran (4 bölüm), 4. bölüm
from kit import *

BOLUM = dict(
    kimlik='efs04_sahmeran4',
    zaman='2026-12-10 12:30',
    baslik='Şahmeran 4. bölüm: Son sır',
    ses='Puck',
    hiz=1.12,
    satirlar=[
        'Şahmeran ölmeden önce son bir sır verdi! Şahmeran, son bölüm.',
        'Askerler Şahmeran’ı yakalar. Şahmeran, Camsab’a kendisinin kaynatılmasını söyler.',
        'Birinci suyu vezire, ikinci suyu padişaha ver, üçüncüsünü sen iç, der.',
        'Vezir ilk sudan içer ve ölür. Padişah ikinci suyla iyileşir.',
        'Üçüncü suyu içen Camsab büyük bir hekim olur. Bazı anlatılara göre o, Lokman Hekim’dir.',
        'Şahmeran resimleri bugün hâlâ Mardin’de evlerin duvarlarını süslüyor. Yeni efsane çok yakında, takip et!',
    ],
    ek={2: 1.0, 4: 0.6},
    aciklama='''Şahmeran ölmeden önce son bir sır verdi! 🐍 Anadolu Efsaneleri: Şahmeran — son bölüm

Askerler Şahmeran’ı yakalar. Şahmeran, Camsab’a kendisinin kaynatılmasını söyler: “Birinci suyu vezire, ikinci suyu padişaha ver, üçüncüsünü sen iç.” Vezir ilk sudan içip ölür, padişah ikinci suyla iyileşir. Üçüncü suyu içen Camsab büyük bir hekim olur; bazı anlatılara göre o, Lokman Hekim’dir.

🎨 Şahmeran resimleri bugün hâlâ Mardin’de evlerin duvarlarını süslüyor.
Yeni efsane çok yakında! Önceki bölümler profilde 👆
Takip et: @hertelden.60snbilgi''',
    etiketler=['#şahmeran', '#anadoluefsaneleri', '#efsane', '#mardin', '#hertelden'],
    ilk_yorum='Sıradaki efsane hangisi olsun? Kız Kulesi mi, Ferhat ile Şirin mi?',
)


def kur(T):
    ac = '#7CE0A0'
    d = T.d
    s = [
        Scene(d[0], [sahmeran_dyn(540, 1000, 1.1, -0.4),
                     A(['ŞAHMERAN’IN', '*SON SIRRI!*'], 480, -0.2, 116, ac, sfx='whoosh'),
                     chip(f'{DIZI} • ŞAHMERAN 4', ac, 1445, T.kel(0, 'Şahmeran'))]),
        Scene(d[1], [kazan_dyn(0.0, None), B(['“Beni *kaynatın*”'], 440, T.kel(1, 'kaynatılmasını'), 60, ac)]),
        Scene(d[2], [kazan_dyn(0.0, T.kel(2, 'Birinci')), B(['Üç *kâse*, üç *kader*'], 420, 0.0, 56, ac)]),
        Scene(d[3], [B(['1. su: *vezir öldü*'], 560, T.kel(3, 'Vezir'), 60, ac, sfx='thump'),
                     B(['2. su: *padişah iyileşti*'], 760, T.kel(3, 'Padişah'), 60, ac, sfx='ding'),
                     E('\U0001F451', 1050, 220, T.kel(3, 'iyileşir'), sfx='pop')]),
        Scene(d[4], [A(['3. SU:', '*BÜYÜK HEKİM*'], 560, 0.0, 120, ac), E('\U0001F33F', 900, 200, 0.4, sfx='pop'),
                     M('Bazı anlatılara göre: Lokman Hekim', 1120, T.kel(4, 'Lokman'), 42)]),
        Scene(d[5], [tablo_dyn(0.0, 820), chip('MARDİN', ac, 400, 0.0),
                     B(['Duvarları hâlâ *süslüyor*'], 1330, T.kel(5, 'süslüyor'), 50, ac),
                     El(follow_btn(), 540, 1440, T.kel(5, 'takip'), 'pop', idle='pulse', sfx='pop')]),
    ]
    return Video(BOLUM['kimlik'], 'Şahmeran 4', ('#060B08', '#13261A'), ('#2E8B57', '#7CE0A0', '#C9A227'), ac, s,
                 {'bpm': 84, 'chords': [[45, 48, 52], [41, 45, 48], [43, 47, 50], [40, 44, 47]]})
