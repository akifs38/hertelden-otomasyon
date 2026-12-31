"""Önizlemesi eksik ya da eskimiş bölümleri bulur (bölüm dosyası, çizim kodu veya ses ayarı değiştiyse).
Kullanım: python araclar/degisen.py [bolumler/belirli.py]   →  GITHUB_OUTPUT: dosyalar=<boşlukla ayrılmış liste>
"""
import sys
import glob, json, os
from ortak import KOK, bekleyenler, bolum_bilgi, cikti_yaz, release_surum, surum


def uzunlar():
    """reels/uzun/ altındaki yatay YouTube videoları (Instagram sırasına girmez); YouTube'a yüklenmiş olanlar atlanır."""
    kayit = os.path.join(KOK, 'veri', 'youtube.json')
    yuklu = json.load(open(kayit, encoding='utf-8')) if os.path.exists(kayit) else {}
    out = []
    for yol in sorted(glob.glob(os.path.join(KOK, 'reels', 'uzun', 'uz*.py'))):
        b = bolum_bilgi(yol)
        if b and b[0] not in yuklu:
            out.append((b[1], os.path.relpath(yol, KOK), b[0]))
    return out


def main():
    belirli = sys.argv[1].strip() if len(sys.argv) > 1 else ''
    liste = []
    for _, yol, kimlik in bekleyenler() + uzunlar():
        if belirli and yol != belirli:
            continue
        s, r = surum(yol), release_surum(kimlik)
        if belirli or s != r:
            print(f'{kimlik}: üretilecek (güncel sürüm {s}, önizleme {r})')
            liste.append(yol)
        else:
            print(f'{kimlik}: önizleme güncel')
    cikti_yaz('dosyalar', ' '.join(liste))


if __name__ == '__main__':
    main()
