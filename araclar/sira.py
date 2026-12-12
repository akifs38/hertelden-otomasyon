"""Sıradaki yayınlanacak bölümü seçer ve GITHUB_OUTPUT'a yazar.

Kural: yalnızca bir paylaşım kuşağının içindeyken (ör. 12:30 / 18:00, ERKEN_DAKIKA önce – GEC_DAKIKA sonra),
o kuşağın henüz yayınlanmamış en eski bölümü. Kuşak dışında (ör. gece) hiçbir şey seçilmez.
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
        if os.environ.get('HERHANGI') == '1':
            secim = hepsi[0] if hepsi else None
        else:
            secim = kusak_secimi(hepsi, simdi)
        if not secim:
            cikti_yaz('bolum', '')
            print('Şu an yayınlanacak bölüm yok (paylaşım kuşağı dışında ya da sırada bölüm yok).')
            return
    z, yol, k = secim[:3]
    hedef = secim[3] if len(secim) > 3 else z
    cikti_yaz('bolum', yol)
    cikti_yaz('kimlik', k)
    cikti_yaz('zaman', hedef.strftime('%Y-%m-%d %H:%M'))
    if hedef != z:
        print(f'{k} aslen {z:%Y-%m-%d %H:%M} için yazılmıştı; kaçırıldığı için bugünkü {hedef:%H:%M} kuşağında paylaşılacak.')


def kusak_secimi(hepsi, simdi):
    """Paylaşım kuşağına göre seçim.

    Kuşak = bölümlerin saatleri (ör. 12:30 efsaneler, 18:00 iller). Yalnızca bugünkü bir kuşağın
    [saat - ERKEN_DAKIKA, saat + GEC_DAKIKA] aralığındaysak paylaşılır; gece geç kalan GitHub
    zamanlayıcısı hiçbir şey paylaşmaz. O kuşağın sırasındaki EN ESKİ yayınlanmamış bölüm seçilir,
    böylece kaçırılan bir gün diziyi bir gün kaydırır ama sıra (plaka sırası, efsane bölümleri) bozulmaz.
    Dönen: (bölümün kendi zamanı, yol, kimlik, paylaşım saati) ya da None.
    """
    gec = timedelta(minutes=int(os.environ.get('GEC_DAKIKA', '90')))
    saatler = sorted({b[0].strftime('%H:%M') for b in hepsi})
    for saat in saatler:
        sa, dk = map(int, saat.split(':'))
        hedef = simdi.replace(hour=sa, minute=dk, second=0, microsecond=0)
        if not (hedef - ONCE <= simdi <= hedef + gec):
            continue
        sira = [b for b in hepsi if b[0].strftime('%H:%M') == saat and b[0] <= hedef]
        if sira:
            z, yol, k = sira[0]
            return (z, yol, k, hedef)
    return None


if __name__ == '__main__':
    main()
