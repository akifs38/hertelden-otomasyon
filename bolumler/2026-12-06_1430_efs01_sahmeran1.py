# Anadolu Efsaneleri — Şahmeran (4 bölüm), 1. bölüm
from kit import *

BOLUM = dict(
    kimlik='efs01_sahmeran1',
    zaman='2026-12-06 14:30',
    baslik='Şahmeran 1. bölüm: Kuyunun dibinde',
    ses='Puck',
    hiz=1.12,
    satirlar=[
        'Arkadaşları onu bir kuyunun dibinde bıraktı! Anadolu Efsaneleri: Şahmeran, birinci bölüm.',
        'Anlatıya göre Tarsus’ta Camsab adında yoksul bir genç yaşardı.',
        'Bir gün arkadaşlarıyla bal dolu bir kuyu bulurlar ve Camsab’ı iple aşağı sarkıtırlar.',
        'Camsab balları yukarı gönderir. Ama arkadaşları balları alınca ipi çeker ve onu orada bırakır!',
        'Karanlıkta yalnız kalan Camsab, bir gün duvardaki çatlaktan sızan bir ışık görür.',
        'O ışığın arkasında ne vardı? Devamı yarın on iki otuzda. Kaçırmamak için takip et!',
    ],
    ek={2: 0.6, 3: 0.8, 4: 0.8},
    aciklama='''Arkadaşları onu bir kuyunun dibinde bıraktı! 🐍 Anadolu Efsaneleri: Şahmeran — 1. bölüm

Tarsus’ta anlatılan efsaneye göre yoksul bir genç olan Camsab, arkadaşlarıyla bal dolu bir kuyu bulur. Arkadaşları balları alınca onu kuyunun dibinde bırakıp gider… Karanlıkta duvardaki bir çatlaktan ışık sızmaktadır.

O ışığın arkasında ne var? 2. bölüm yarın 12:30’da 👀
Takip et: @hertelden.60snbilgi''',
    etiketler=['#şahmeran', '#anadoluefsaneleri', '#efsane', '#tarsus', '#hertelden'],
    ilk_yorum='Şahmeran efsanesini daha önce duymuş muydun? Yorumlara yaz!',
)


def kur(T):
    ac = '#7CE0A0'
    d = T.d
    s = [
        Scene(d[0], [kuyu_dyn(adam_y=1, t_ip_cek=0.4, t0=-0.3),
                     A(['ARKADAŞLARI ONU', '*KUYUDA BIRAKTI!*'], 480, -0.2, 112, ac, sfx='whoosh'),
                     chip(f'{DIZI} • ŞAHMERAN 1', ac, 1445, T.kel(0, 'Anadolu'))]),
        Scene(d[1], [chip('TARSUS', ac, 400, 0.0), kasaba_dyn(0.0, 0.3),
                     A('*CAMSAB*', 560, T.kel(1, 'Camsab'), 120, ac),
                     M('yoksul bir genç', 680, T.kel(1, 'yoksul'), 44)]),
        Scene(d[2], [B(['*Bal dolu* bir kuyu…'], 420, T.kel(2, 'bal dolu'), 56, ac),
                     kuyu_dyn(t_inis=T.kel(2, 'iple'), t_petek=0.0, arkadas=True)]),
        Scene(d[3], [kuyu_dyn(adam_y=1, t_petek=0.0, t_ip_cek=T.kel(3, 'ipi')),
                     B(['Balları alıp', '*ipi çektiler!*'], 420, T.kel(3, 'ipi') - 0.2, 60, ac, sfx='thump')]),
        Scene(d[4], [kuyu_dyn(adam_y=1, t_isik=T.kel(4, 'ışık') - 0.3),
                     B(['Karanlıkta *bir ışık…*'], 420, T.kel(4, 'ışık'), 58, ac)]),
        hikaye_cta(d[5], ac, ['O IŞIĞIN ARKASINDA', '*NE VARDI?*'], 0.0, T.kel(5, 'takip')),
    ]
    return Video(BOLUM['kimlik'], 'Şahmeran 1', ('#060B08', '#13261A'), ('#2E8B57', '#7CE0A0', '#C9A227'), ac, s,
                 {'bpm': 84, 'chords': [[45, 48, 52], [41, 45, 48], [43, 47, 50], [40, 44, 47]]})
