# Anadolu Efsaneleri — Şahmeran (4 bölüm), 3. bölüm
from kit import *

BOLUM = dict(
    kimlik='efs03_sahmeran3',
    zaman='2026-12-09 12:30',
    baslik='Şahmeran 3. bölüm: Hamam',
    ses='Puck',
    hiz=1.12,
    satirlar=[
        'Tek bir şart vardı: Asla hamama girme! Şahmeran, üçüncü bölüm.',
        'Şahmeran, Camsab’ı evine gönderir. Ama onu kimseye anlatmamasını ve hamama girmemesini ister.',
        'Yıllar sonra Tarsus’un padişahı ağır hastalanır. Kötü kalpli vezir, ilacın Şahmeran’ın eti olduğunu söyler.',
        'Şahmeran’ı görenin teni pul pul olurmuş. Vezir bütün erkekleri hamama çağırtır.',
        'Camsab hamama girince sırrı ortaya çıkar. Askerler onu Şahmeran’ın yerini söylemeye zorlar.',
        'Şahmeran’ı yakalayabilecekler mi? Devamı yarın on iki otuzda. Kaçırmamak için takip et!',
    ],
    ek={3: 0.8, 4: 0.8},
    aciklama='''Tek bir şart vardı: Asla hamama girme! 🛁🐍 Anadolu Efsaneleri: Şahmeran — 3. bölüm

Şahmeran, Camsab’ı evine gönderir ama iki şart koyar: onu kimseye anlatmayacak ve hamama girmeyecek. Yıllar sonra Tarsus’un padişahı hastalanır; kötü kalpli vezir, ilacın Şahmeran’ın eti olduğunu söyler. Şahmeran’ı görenin teni pul pul olduğu için vezir bütün erkekleri hamama çağırtır… Camsab’ın sırrı ortaya çıkar.

Şahmeran’ı yakalayabilecekler mi? Son bölüm yarın 12:30’da 👀
Önceki bölümler profilde 👆
Takip et: @hertelden.60snbilgi''',
    etiketler=['#şahmeran', '#anadoluefsaneleri', '#efsane', '#tarsus', '#hertelden'],
    ilk_yorum='Camsab sözünü tutmalı mıydı? Yorumlara yaz!',
)


def kur(T):
    ac = '#7CE0A0'
    d = T.d
    s = [
        Scene(d[0], [hamam_dyn(-0.3, None, 1300),
                     A(['ASLA', '*HAMAMA GİRME!*'], 480, -0.2, 116, ac, sfx='whoosh'),
                     chip(f'{DIZI} • ŞAHMERAN 3', ac, 1445, T.kel(0, 'Şahmeran'))]),
        Scene(d[1], [sahmeran_dyn(380, 1000, 0.9, 0.0), E('\U0001F92B', 820, 180, T.kel(1, 'kimseye'), sfx='pop'),
                     E('\U0001F6AB', 1120, 150, T.kel(1, 'hamama'), x=820, sfx='pop'),
                     B(['İki şart: *anlatma*,', '*hamama girme!*'], 430, T.kel(1, 'kimseye'), 54, ac)]),
        Scene(d[2], [saray_dyn(0.0, T.kel(2, 'vezir'), 1350), B(['Padişah *ağır hasta*'], 420, T.kel(2, 'padişahı'), 56, ac),
                     M('Vezir: “İlaç Şahmeran’ın eti!”', 520, T.kel(2, 'ilacın'), 42)]),
        Scene(d[3], [hamam_dyn(0.0, None), B(['Herkes *hamama!*'], 420, T.kel(3, 'hamama'), 60, ac),
                     M('Şahmeran’ı görenin teni pul pul olurmuş', 520, 0.2, 40)]),
        Scene(d[4], [hamam_dyn(0.0, T.kel(4, 'sırrı')), B(['Sır *ortaya çıktı!*'], 420, T.kel(4, 'sırrı'), 60, ac, sfx='thump')]),
        hikaye_cta(d[5], ac, ['ŞAHMERAN’I', '*YAKALAYACAKLAR MI?*'], 0.0, T.kel(5, 'takip')),
    ]
    return Video(BOLUM['kimlik'], 'Şahmeran 3', ('#060B08', '#13261A'), ('#2E8B57', '#7CE0A0', '#C9A227'), ac, s,
                 {'bpm': 84, 'chords': [[45, 48, 52], [41, 45, 48], [43, 47, 50], [40, 44, 47]]})
