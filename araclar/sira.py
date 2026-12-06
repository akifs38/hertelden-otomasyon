"""Sıradaki yayınlanacak bölümü seçer ve GITHUB_OUTPUT'a yazar.

Kural: zamanı gelmiş (veya ERKEN_DAKIKA içinde gelecek) ve henüz yayınlanmamış en eski bölüm.
HERHANGI=1 ise (deneme çalışması) zamanı beklemeden en yakın bölümü seçer.
Kullanım: python araclar/sira.py [bolumler/belirli.py]
"""
import os, sys
from datetime import datetime, timedelta
from ortak import TZ, bekleyenler, bolum_bilgi, cikti_yaz, KOK

ONCE = timedelta(minutes=int(os.environ.get('ERKEN_DAKIKA', '60')))


def main():
    komut = os.path.join(KOK, 'komut', 'hemen.txt')
    if os.environ.get('GITHUB_EVENT_NAME') == 'push' and os.path.exists(komut):
        sys.argv[1:] = [open(komut, encoding='utf-8').read().strip().splitlines()[0]]
        print(f'Hemen paylaş komutu: {sys.argv[1]}')
    if len(sys.argv) > 1 and sys.argv[1].strip():
        yol = sys.argv[1].strip()
        k, z = bolum_bilgi(os.path.join(KOK, yol))
        secim = (z, yol, k)
    else:
        simdi = datetime.now(TZ)
        hepsi = bekleyenler()
        if os.environ.get('HERHANGI') != '1':
            hepsi = [b for b in hepsi if b[0] <= simdi + ONCE]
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
