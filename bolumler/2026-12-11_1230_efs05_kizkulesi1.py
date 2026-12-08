# Anadolu Efsaneleri — Kız Kulesi (3 bölüm), 1. bölüm
from kit import *

BOLUM = dict(
    kimlik='efs05_kizkulesi1',
    zaman='2026-12-11 12:30',
    baslik='Kız Kulesi 1. bölüm: Kehanet',
    ses='Puck',
    hiz=1.12,
    satirlar=[
        'Prensesin kaderinde bir yılan vardı! Anadolu Efsaneleri: Kız Kulesi, birinci bölüm.',
        'Anlatıya göre Bizans zamanında bir kralın çok sevdiği bir kızı vardı.',
        'Bir gün saraya ünlü bir kâhin gelir. Kral, kızının geleceğini sorar.',
        'Kâhin küreye bakar: On sekizinci doğum gününde onu bir yılan sokacak!',
        'Kral, kızını hiçbir yılanın ulaşamayacağı bir yere saklamaya karar verir.',
        'Kral onu nereye saklayacaktı? Devamı yarın on iki otuzda. Kaçırmamak için takip et!',
    ],
    ek={3: 0.5},
    aciklama='''Prensesin kaderinde bir yılan vardı! 🐍🔮 Anadolu Efsaneleri: Kız Kulesi — 1. bölüm

Anlatıya göre Bizans zamanında bir kralın çok sevdiği bir kızı vardır. Bir gün saraya ünlü bir kâhin gelir ve kral, kızının geleceğini sorar. Kâhin küreye bakar: “18. doğum gününde onu bir yılan sokacak!” Kral, kızını hiçbir yılanın ulaşamayacağı bir yere saklamaya karar verir…

Kral onu nereye saklayacak? 2. bölüm yarın 12:30’da 👀
Önceki bölümler profilde 👆
Takip et: @hertelden.60snbilgi''',
    etiketler=['#kızkulesi', '#anadoluefsaneleri', '#efsane', '#istanbul', '#hertelden'],
    ilk_yorum='Sence kehanetten kaçmak mümkün mü? Yorumlara yaz!',
)


def kur(T):
    ac = '#FFC857'
    d = T.d
    s = [
        Scene(d[0], [kahin_dyn(540, 1070, 1.05, -0.3, t_yilan=-0.3, ac=ac),
                     A(['KADERİNDE', '*BİR YILAN VARDI!*'], 480, -0.2, 112, ac, sfx='whoosh'),
                     chip(f'{DIZI} • KIZ KULESİ 1', ac, 1445, T.kel(0, 'Anadolu'))]),
        Scene(d[1], [chip('BİZANS • İSTANBUL', ac, 400, 0.0),
                     bizans_saray_dyn(0.0, 1300, t_kral=T.kel(1, 'kralın'), t_kiz=T.kel(1, 'kızı')),
                     B(['Bir *kral* ve', 'çok sevdiği *kızı*'], 580, T.kel(1, 'kralın'), 60, ac)]),
        Scene(d[2], [B(['Ünlü bir *kâhin*'], 430, T.kel(2, 'kâhin'), 60, ac),
                     kisi_dyn(270, 1390, 1.6, (120, 36, 60), 0.0, tip='kral'),
                     kahin_dyn(670, 1090, 0.9, T.kel(2, 'kâhin') - 0.2, ac=ac),
                     M('Kral, kızının geleceğini sordu', 560, T.kel(2, 'geleceğini'), 42)]),
        Scene(d[3], [kahin_dyn(540, 1140, 0.95, 0.0, t_yilan=T.kel(3, 'yılan') - 0.1, ac=ac),
                     B(['“*18.* doğum gününde…”'], 420, T.kel(3, 'On sekizinci'), 58, ac),
                     A(['ONU BİR', '*YILAN SOKACAK!*'], 610, T.kel(3, 'yılan'), 92, ac, sfx='thump')]),
        Scene(d[4], [kizkulesi_dyn(0.0, 1200, kule=None, t_soru=T.kel(4, 'bir yere'), ac=ac),
                     B(['Hiçbir yılanın', '*ulaşamayacağı* bir yer…'], 470, T.kel(4, 'hiçbir'), 56, ac),
                     E('\U0001F40D', 740, 150, T.kel(4, 'yılanın'), sfx='pop'),
                     E('\U0001F6AB', 740, 200, T.kel(4, 'ulaşamayacağı'), sfx='pop')]),
        hikaye_cta(d[5], ac, ['ONU NEREYE', '*SAKLAYACAKTI?*'], 0.0, T.kel(5, 'takip')),
    ]
    return Video(BOLUM['kimlik'], 'Kız Kulesi 1', ('#050B18', '#102A4C'), ('#1F5FA8', '#5BA8E0', '#C9A227'), ac, s,
                 {'bpm': 84, 'chords': [[50, 53, 57], [46, 50, 53], [48, 52, 55], [45, 49, 52]]})
