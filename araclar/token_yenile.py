"""Instagram uzun ömürlü erişim anahtarını (60 gün) yeniler.
Yeni anahtar farklıysa ve GH_PAT tanımlıysa GitHub sırrını (IG_TOKEN) otomatik günceller."""
import os, subprocess, sys
import requests

token = os.environ.get('IG_TOKEN')
if not token:
    sys.exit('IG_TOKEN tanımlı değil.')
r = requests.get('https://graph.instagram.com/refresh_access_token',
                 params={'grant_type': 'ig_refresh_token', 'access_token': token}, timeout=30)
if r.status_code != 200:
    # Unified Login (Business Integration System User) anahtarları bu uçla yenilenmez;
    # süreleri uygulama panelindeki yapılandırmada yazar (çoğu zaman süresizdir).
    print(f'Bu uçla yenilenmedi (HTTP {r.status_code}). Unified Login anahtarıysa yenileme gerekmeyebilir; '
          f'panelde anahtarın süresine bak.')
    sys.exit(0)
j = r.json()
yeni = j.get('access_token', '')
if yeni:
    print(f'::add-mask::{yeni}')  # günlükte görünmesin
gun = int(j.get('expires_in', 0)) // 86400
print(f'Anahtar yenilendi, {gun} gün geçerli.')
if yeni and yeni != token:
    if os.environ.get('GH_TOKEN'):
        subprocess.run(['gh', 'secret', 'set', 'IG_TOKEN', '--body', yeni], check=True)
        print('GitHub sırrı IG_TOKEN güncellendi.')
    else:
        print('UYARI: Yeni anahtar farklı ama GH_PAT tanımlı değil; IG_TOKEN sırrını elle güncelleyin.')
