"""gorsel_istek/istek.txt'deki sorgular için Commons'ta fotoğraf adayı arar, temas sayfalarını
"adaylar-<etiket>" adlı GitHub Release'ine yükler (bölüm yazan görev indirip bakarak seçer).

istek.txt biçimi:
  1. satır: etiket (ör. il10_balikesir)
  sonraki satırlar: her satıra bir arama sorgusu (İngilizce ya da Türkçe, kısa: "Ayvalık", "Kaz Dağları")
"""
import json, os, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gorsel

KOK = gorsel.KOK
satir = [s.strip() for s in open(os.path.join(KOK, 'gorsel_istek', 'istek.txt'), encoding='utf-8') if s.strip()]
etiket, sorgular = satir[0].split()[0], satir[1:]
klasor = os.path.join(KOK, 'adaylar')
os.makedirs(klasor, exist_ok=True)
hepsi = {}
for i, q in enumerate(sorgular):
    try:
        ad = gorsel.ara(q)
    except Exception as e:
        print(f'{q}: hata {e}')
        continue
    hepsi[f'{i:02d} {q}'] = [{k: b[k] for k in ('baslik', 'en', 'boy', 'lisans', 'yazar', 'aciklama')} for b in ad]
    if ad:
        gorsel._temas(ad, f'{i:02d}. {q}', os.path.join(klasor, f'aday_{i:02d}.jpg'))
    print(f'{q}: {len(ad)} aday')
json.dump(hepsi, open(os.path.join(klasor, 'adaylar.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
tag = f'adaylar-{etiket}'
subprocess.run(['gh', 'release', 'delete', tag, '--yes', '--cleanup-tag'], capture_output=True)
dosyalar = sorted(os.path.join(klasor, f) for f in os.listdir(klasor))
subprocess.run(['gh', 'release', 'create', tag, '--prerelease', '--title', f'Fotoğraf adayları · {etiket}',
                '--notes', 'Bölüm yazımı için Wikimedia Commons fotoğraf adayları (otomatik).', *dosyalar], check=True)
print(f'Yüklendi: {tag} ({len(dosyalar)} dosya)')
