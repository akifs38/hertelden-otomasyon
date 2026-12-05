"""Önizlemesi eksik ya da eskimiş bölümleri bulur (bölüm dosyası, çizim kodu veya ses ayarı değiştiyse).
Kullanım: python araclar/degisen.py [bolumler/belirli.py]   →  GITHUB_OUTPUT: dosyalar=<boşlukla ayrılmış liste>
"""
import sys
from ortak import bekleyenler, cikti_yaz, release_surum, surum


def main():
    belirli = sys.argv[1].strip() if len(sys.argv) > 1 else ''
    liste = []
    for _, yol, kimlik in bekleyenler():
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
