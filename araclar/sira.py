"""Sıradaki yayınlanacak bölümü seçer ve GITHUB_OUTPUT'a yazar.

Kural: zamanı gelmiş (veya ERKEN_DAKIKA içinde gelecek) ve henüz yayınlanmamış en eski bölüm.
HERHANGI=1 ise (deneme çalışması) zamanı beklemeden en yakın bölümü seçer.
Kullanım: python araclar/sira.py [bolumler/belirli.py]
"""
import os, sys
from datetime import datetime, timedelta
from ortak import TZ, bekleyenler, bolum_bilgi, cikti_yaz, KOK

ONCE = timedelta(minutes=int(os.environ.get('ERKEN_DAKIKA', '60')))


EYLEMLER = ('reels', 'hikaye', 'otomatik')


def main():
    mod = 'reels'
    if os.environ.get('GITHUB_EVENT_NAME') == 'push':
        # komut/komut.txt içeriği: "<reels|hikaye> <bolum_yolu> [not]". Anlaşılmazsa hiçbir şey yapılmaz.
        komut = os.path.join(KOK, 'komut', 'komut.txt')
        parca = open(komut, encoding='utf-8').read().split() if os.path.exists(komut) else []
        if parca and parca[0] == 'otomatik':
            # Planlı görevden gelen tetik: zamanı gelen bölümü seç, paylaşım saatini bekle
            cikti_yaz('mod', 'reels')
            cikti_yaz('bekle', '1')
            parca = []
            mod = 'otomatik'
        elif len(parca) < 2 or parca[0] not in EYLEMLER or not os.path.exists(os.path.join(KOK, parca[1])):
            cikti_yaz('mod', '')
            cikti_yaz('bolum', '')
            print(f'Komut anlaşılmadı, hiçbir şey yapılmadı: {parca}')
            return
        else:
            mod = parca[0]
            sys.argv[1:] = [parca[1]]
            print(f'Komut: {mod} {parca[1]}')
    if mod != 'otomatik':
        cikti_yaz('mod', mod)
    if len(sys.argv) > 1 and sys.argv[1].strip():
        yol = sys.argv[1].strip()
        k, z = bolum_bilgi(os.path.join(KOK, yol))
        secim = (z, yol, k)
    else:
        simdi = datetime.now(TZ)
        hepsi = bekleyenler()
        if os.environ.get('HERHANGI') != '1':
            hepsi = [b for b in hepsi if b[0] <= simdi + ONCE]
            # Önce bu kuşağın bölümü (son 2 saat içinde/önümüzdeki saat); gecikmiş eski bölüm ancak başka yoksa
            guncel = [b for b in hepsi if b[0] >= simdi - timedelta(hours=2)]
            hepsi = guncel or hepsi
        if not hepsi:
            cikti_yaz('bolum', '')
            print('Şu an yayınlanacak bölüm yok.')
            return
        secim = hepsi[0]
    z, yol, k = secim
    cikti_yaz('bolum', yol)
    cikti_yaz('kimlik', k)
    cikti_yaz('zaman', z.strftime('%Y-%m-%d %H:%M'))


if __name__ == '__main__':
    main()
