"""Üretilen videoları, açıklamasıyla birlikte GitHub Releases'a "önizleme" olarak koyar.
Telefonda Releases sayfasından video izlenip açıklama okunabilir.
Kullanım: python araclar/onizleme_yukle.py cikti bolumler/a.py bolumler/b.py ...
"""
import json, os, sys, tempfile
from ortak import gh, surum, bolum_bilgi, KOK

cikti, dosyalar = sys.argv[1], sys.argv[2:]
for yol in dosyalar:
    kimlik, _ = bolum_bilgi(os.path.join(KOK, yol))
    if not os.path.exists(os.path.join(cikti, f'{kimlik}.mp4')):
        print(f'{kimlik}: video üretilemedi, önizleme atlandı')
        continue
    b = json.load(open(os.path.join(cikti, f'{kimlik}.json'), encoding='utf-8'))
    etiket = f'onizleme-{kimlik}'
    notlar = (f"**Paylaşım:** {b['zaman']} (TSİ)  \n**Süre:** {b['sure']} sn  \n**Bölüm dosyası:** `{yol}`\n\n"
              f"### Açıklama ve etiketler\n```\n{b['aciklama']}\n```\n"
              f"### İlk yorum\n{b.get('ilk_yorum') or '—'}\n\n"
              + (f"⚠️ **İndirilemeyen fotoğraflar** (yerine il haritası kondu): {', '.join(b['eksik_gorsel'])}\n\n"
                 if b.get('eksik_gorsel') else '') +
              f"Beğenmediysen paylaşım saatinden önce bölüm dosyasını sil ya da düzelt; video yeniden üretilir.\n\n"
              f"<!-- surum:{surum(yol)} -->")
    with tempfile.NamedTemporaryFile('w', suffix='.md', delete=False, encoding='utf-8') as f:
        f.write(notlar)
    gh('release', 'delete', etiket, '--yes', '--cleanup-tag', check=False)
    gh('release', 'create', etiket, '--prerelease', '--title', f"Önizleme · {b['baslik']} · {b['zaman']}",
       '--notes-file', f.name, *[os.path.join(cikti, f'{kimlik}{u}') for u in ('.mp4', '.jpg', '.json', '_kareler.jpg')
                                 if os.path.exists(os.path.join(cikti, f'{kimlik}{u}'))])
    print(f'Önizleme yüklendi: {etiket}')
