# Anadolu Efsaneleri — Şahmeran (4 bölüm), 2. bölüm
from kit import *

BOLUM = dict(
    kimlik='efs02_sahmeran2',
    zaman='2026-12-08 12:30',
    baslik='Şahmeran 2. bölüm: Yılanların kraliçesi',
    ses='Puck',
    hiz=1.12,
    satirlar=[
        'Duvarın arkasında yılanların kraliçesi yaşıyordu! Şahmeran, ikinci bölüm.',
        'Camsab çatlağı kazar ve ışığa doğru ilerler. Karşısına rengârenk, büyülü bir bahçe çıkar.',
        'Bahçenin her yeri yılanlarla doludur. Ama hiçbiri ona saldırmaz.',
        'Ve karşısına belden yukarısı insan, belden aşağısı yılan olan Şahmeran çıkar.',
        'Şahmeran ona yıllarca bitkilerin ve hastalıkların sırlarını öğretir. Ama Camsab evini özler.',
        'Şahmeran onu bırakacak mıydı? Devamı yarın on iki otuzda. Kaçırmamak için takip et!',
    ],
    ek={2: 0.6, 3: 1.0},
    aciklama='''Duvarın arkasında yılanların kraliçesi yaşıyordu! 🐍👑 Anadolu Efsaneleri: Şahmeran — 2. bölüm

Camsab duvardaki çatlağı kazar ve büyülü bir bahçeye çıkar. Her yer yılan doludur ama hiçbiri ona dokunmaz. Karşısına belden yukarısı insan, belden aşağısı yılan olan Şahmeran çıkar. Ona yıllarca bitkilerin ve hastalıkların sırlarını öğretir… Ama Camsab evini özlemektedir.

Şahmeran onu bırakacak mı? 3. bölüm yarın 12:30’da 👀
1. bölümü kaçırdıysan profilde 👆
Takip et: @hertelden.60snbilgi''',
    etiketler=['#şahmeran', '#anadoluefsaneleri', '#efsane', '#masal', '#hertelden'],
    ilk_yorum='Sence Şahmeran, Camsab’ı bırakır mı? Yorumlara yaz!',
)


def kur(T):
    ac = '#7CE0A0'
    d = T.d
    s = [
        Scene(d[0], [bahce_dyn(-0.3, 5, 1060), sahmeran_dyn(540, 980, 1.05, -0.4),
                     A(['YILANLARIN', '*KRALİÇESİ!*'], 480, -0.2, 116, ac, sfx='whoosh'),
                     chip(f'{DIZI} • ŞAHMERAN 2', ac, 1445, T.kel(0, 'Şahmeran'))]),
        Scene(d[1], [kuyu_dyn(adam_y=1, t_isik=0.0),
                     B(['Işığa doğru *kazdı…*'], 420, T.kel(1, 'kazar'), 58, ac)]),
        Scene(d[2], [B(['Büyülü bir *bahçe*'], 420, 0.0, 60, ac), bahce_dyn(0.0, 9, 760),
                     M('Hiçbir yılan ona dokunmadı', 640, T.kel(2, 'hiçbiri'), 42)]),
        Scene(d[3], [bahce_dyn(0.0, 4, 1100), sahmeran_dyn(540, 1000, 1.15, T.kel(3, 'Şahmeran') - 0.6),
                     A('*ŞAHMERAN*', 470, T.kel(3, 'Şahmeran'), 130, ac, sfx='ding')]),
        Scene(d[4], [B(['Bitkilerin ve hastalıkların', '*sırlarını* öğretti'], 440, 0.0, 52, ac),
                     E('\U0001F33F', 760, 220, 0.2, sfx='pop'), E('\U0001F3E0', 1120, 160, T.kel(4, 'evini'), sfx='pop'),
                     M('Ama Camsab evini özledi…', 1290, T.kel(4, 'evini'), 44)]),
        hikaye_cta(d[5], ac, ['ONU BIRAKACAK', '*MIYDI?*'], 0.0, T.kel(5, 'takip')),
    ]
    return Video(BOLUM['kimlik'], 'Şahmeran 2', ('#060B08', '#13261A'), ('#2E8B57', '#7CE0A0', '#C9A227'), ac, s,
                 {'bpm': 84, 'chords': [[45, 48, 52], [41, 45, 48], [43, 47, 50], [40, 44, 47]]})
