"""Bir bölüm dosyasından seslendirmeli Reels videosu üretir.

Kullanım:  python araclar/uret.py bolumler/2026-12-07_2030_il01_adana.py --cikti site [--sahte-ses]
Çıktı:     site/<kimlik>.mp4, site/<kimlik>.jpg, site/<kimlik>.json (açıklama + hashtag)
"""
import argparse, importlib.util, json, os, subprocess, sys
from multiprocessing import Pool
import numpy as np

KOK = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
sys.path.insert(0, os.path.join(KOK, 'reels'))
sys.path.insert(0, os.path.join(KOK, 'araclar'))

import ses  # noqa: E402
from kit import Zaman  # noqa: E402
from engine import render_scene, finish  # noqa: E402

VIDEO = None
GECICI = None


def bolum_yukle(yol):
    spec = importlib.util.spec_from_file_location('bolum_' + os.path.basename(yol)[:-3].replace('-', '_'), yol)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def aciklama_metni(b):
    etiket = b.get('etiketler', [])
    if len(etiket) > 5:
        raise ValueError('Instagram en fazla 5 hashtag kabul ediyor.')
    metin = b['aciklama'].strip() + ('\n\n' + ' '.join(etiket) if etiket else '')
    if len(metin) > 2200:
        raise ValueError('Açıklama 2200 karakteri aşıyor.')
    return metin


def _is(si):
    return render_scene(VIDEO, si, GECICI)


def uret(yol, cikti, sahte=False):
    global VIDEO, GECICI
    mod = bolum_yukle(yol)
    b = mod.BOLUM
    satirlar = b['satirlar']
    if b.get('hiz'):
        os.environ['TTS_HIZ'] = str(b['hiz'])  # bölüme özel konuşma hızı
    sesler = [ses.sentezle(s, b.get('ses', os.environ.get('TTS_SES', 'Kore')), b.get('stil', os.environ.get('TTS_STIL', '')), sahte)
              for s in satirlar]
    konusma = [len(x) / ses.SR for x in sesler]
    T = Zaman(konusma, satirlar, ek=b.get('ek'))
    VIDEO = mod.kur(T)
    if len(VIDEO.scenes) != len(satirlar):
        raise ValueError(f'Sahne sayısı ({len(VIDEO.scenes)}) satır sayısına ({len(satirlar)}) eşit olmalı.')
    for sc, d in zip(VIDEO.scenes, T.d):
        sc.dur = d
    VIDEO.total = sum(T.d)
    GECICI = os.path.join(KOK, '.gecici', b['kimlik'])
    os.makedirs(GECICI, exist_ok=True)
    os.makedirs(cikti, exist_ok=True)
    with Pool(os.cpu_count() or 2) as p:
        list(p.imap_unordered(_is, range(len(VIDEO.scenes))))
    iz = np.zeros(int((T.toplam + 0.5) * ses.SR))
    for x, t0 in zip(sesler, T.baslangic):
        i0 = int((t0 + T.bas) * ses.SR)
        iz[i0:i0 + len(x)] += x[:max(0, len(iz) - i0)]
    mp4 = os.path.join(cikti, f"{b['kimlik']}.mp4")
    finish(VIDEO, GECICI, mp4, voice=iz)
    subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-ss', '0.5', '-i', mp4, '-frames:v', '1', '-vf', 'scale=540:960',
                    '-q:v', '4', os.path.join(cikti, f"{b['kimlik']}.jpg")], check=True)
    bilgi = {'kimlik': b['kimlik'], 'zaman': b['zaman'], 'baslik': b.get('baslik', ''), 'aciklama': aciklama_metni(b),
             'ilk_yorum': b.get('ilk_yorum', ''), 'sure': round(T.toplam, 2), 'video': f"{b['kimlik']}.mp4"}
    with open(os.path.join(cikti, f"{b['kimlik']}.json"), 'w', encoding='utf-8') as f:
        json.dump(bilgi, f, ensure_ascii=False, indent=2)
    print(f"Hazır: {mp4} ({T.toplam:.1f} sn)")
    return bilgi


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('bolum')
    ap.add_argument('--cikti', default='site')
    ap.add_argument('--sahte-ses', action='store_true', help='API çağırmadan sahte sesle dene')
    a = ap.parse_args()
    uret(a.bolum, a.cikti, a.sahte_ses)
