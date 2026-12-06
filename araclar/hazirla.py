"""Yayın için videoyu hazırlar: önizlemesi güncelse onu indirir (onaylanan video aynen paylaşılsın diye),
değilse yeniden üretir. Ayrıca GitHub Pages için küçük bir index.html yazar.
Kullanım: python araclar/hazirla.py bolumler/x.py site
"""
import os, shutil, subprocess, sys
from ortak import bolum_bilgi, gh, release_surum, surum, KOK

yol, site = sys.argv[1], sys.argv[2]
yayinlanmis = len(sys.argv) > 3 and sys.argv[3] == 'hikaye'  # paylaşılmış videonun aynısı kullanılsın
kimlik, zaman = bolum_bilgi(os.path.join(KOK, yol))
os.makedirs(site, exist_ok=True)
s = surum(yol)
if (yayinlanmis or release_surum(kimlik) == s) and gh('release', 'download', f'onizleme-{kimlik}', '-D', site, '--clobber',
                                     '-p', f'{kimlik}.mp4', '-p', f'{kimlik}.json', check=False).returncode == 0:
    print(f'Önizlemedeki video kullanılıyor ({s}).')
else:
    print('Güncel önizleme yok, video üretiliyor…')
    subprocess.run([sys.executable, os.path.join(KOK, 'araclar', 'uret.py'), yol, '--cikti', site], check=True)
with open(os.path.join(site, 'index.html'), 'w', encoding='utf-8') as f:
    f.write(f'<!doctype html><meta charset="utf-8"><title>hertelden</title>'
            f'<video src="{kimlik}.mp4" controls playsinline style="max-height:90vh"></video>')
os.makedirs('bilgi', exist_ok=True)
shutil.copy(os.path.join(site, f'{kimlik}.json'), os.path.join('bilgi', f'{kimlik}.json'))
