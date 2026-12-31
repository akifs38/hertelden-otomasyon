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


def aciklama_metni(b, kunye=''):
    etiket = b.get('etiketler', [])
    if len(etiket) > 5:
        raise ValueError('Instagram en fazla 5 hashtag kabul ediyor.')
    metin = b['aciklama'].strip() + ('\n\n' + kunye if kunye else '') + ('\n\n' + ' '.join(etiket) if etiket else '')
    if len(metin) > 2200:
        raise ValueError('Açıklama 2200 karakteri aşıyor.')
    return metin


def _is(si):
    return render_scene(VIDEO, si, GECICI)


def kareler(mp4, yol, aralik=2.0):
    """Önizleme için her `aralik` saniyeden bir kare: tek bir temas sayfası (jpg)."""
    subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', mp4, '-vf',
                    f'fps=1/{aralik},scale=216:384,tile=8x4:padding=4:color=black', '-frames:v', '1', '-q:v', '4', yol],
                   check=True)


def uret_belgesel(yol, b, cikti, sahte=False):
    """2. sürüm (bicim='belgesel'): gerçek fotoğraflar + harita + kelime kelime altyazı."""
    import gorsel
    import belgesel
    metinler = [v.metin for v in b['vuruslar']]
    os.environ['TTS_HIZ'] = str(b.get('hiz', 1.0))
    sesad = b.get('ses', os.environ.get('TTS_SES', 'Kore'))
    stil = b.get('stil', os.environ.get('TTS_STIL', ''))
    sesler = [ses.sentezle(m, sesad, stil, sahte) for m in metinler]
    yollar, bilgiler, cevrimdisi = {}, [], False
    for v in b['vuruslar']:
        for g in v.gorsel:
            if isinstance(g, belgesel.Foto) and g.dosya not in yollar:
                try:
                    jpg, bilgi = gorsel.indir(g.dosya, sadece_onbellek=bool(cevrimdisi))
                    yollar[g.dosya] = jpg
                    bilgiler.append(bilgi)
                except Exception as e:  # indirilemeyen fotoğraf yerine il haritası kullanılır
                    print(f'::warning title=Görsel::{g.dosya}: {str(e)[:200]}')
                    cevrimdisi = cevrimdisi or ('yanıt vermedi' in str(e) and not os.environ.get('GITHUB_ACTIONS'))
    video = belgesel.Belgesel(b, sesler, yollar)
    gecici = os.path.join(KOK, '.gecici', b['kimlik'])
    if os.path.isdir(gecici):
        for f in os.listdir(gecici):
            os.remove(os.path.join(gecici, f))
    os.makedirs(gecici, exist_ok=True)
    os.makedirs(cikti, exist_ok=True)
    parcalar = belgesel.ciz(video, gecici)
    mp4 = os.path.join(cikti, f"{b['kimlik']}.mp4")
    belgesel.birlestir(video, parcalar, gecici, mp4)
    subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-ss', '0.3', '-i', mp4, '-frames:v', '1', '-vf', 'scale=540:960',
                    '-q:v', '4', os.path.join(cikti, f"{b['kimlik']}.jpg")], check=True)
    kareler(mp4, os.path.join(cikti, f"{b['kimlik']}_kareler.jpg"))
    kunye = gorsel.kunye(bilgiler)
    bilgi = {'kimlik': b['kimlik'], 'zaman': b['zaman'], 'baslik': b.get('baslik', ''), 'aciklama': aciklama_metni(b, kunye),
             'ilk_yorum': b.get('ilk_yorum', ''), 'sure': round(video.toplam, 2), 'video': f"{b['kimlik']}.mp4",
             'eksik_gorsel': [g for v in b['vuruslar'] for g in [x.dosya for x in v.gorsel if isinstance(x, belgesel.Foto)]
                              if g not in yollar]}
    with open(os.path.join(cikti, f"{b['kimlik']}.json"), 'w', encoding='utf-8') as f:
        json.dump(bilgi, f, ensure_ascii=False, indent=2)
    print(f"Hazır: {mp4} ({video.toplam:.1f} sn, {len(yollar)} fotoğraf, eksik: {len(bilgi['eksik_gorsel'])})")
    return bilgi


def uret_dram(yol, b, cikti, sahte=False):
    """Kısa animasyon hikâyeleri (bicim='dram'): reels/dram altındaki çizim motoru."""
    # satir_ses={5: dict(ses='Charon', stil='…', hiz=1.0, sus=.5)}: o satırı başka bir ses/stil/hızla okut
    ozel = b.get('satir_ses', {})
    sesler = []
    for i, m in enumerate(b['satirlar']):
        o = ozel.get(i, {})
        os.environ['TTS_HIZ'] = str(o.get('hiz', b.get('hiz', 1.0)))
        sesler.append(ses.sentezle(m, o.get('ses', b.get('ses', 'Kore')), o.get('stil', b.get('stil', '')), sahte))
    from belgesel import sessizlik_kisalt
    try:
        import skia  # noqa: F401
    except ImportError:  # sunucuda OpenGL kitaplıkları yoksa kur
        subprocess.run('sudo apt-get install -y -qq libegl1 libgl1 libgles2 > /dev/null', shell=True, check=False)
    from dram import motor
    sesler = [sessizlik_kisalt(x, ozel.get(i, {}).get('sus', b.get('sus', .34))) for i, x in enumerate(sesler)]  # cümle içi uzun duraklar
    gecici = os.path.join(KOK, '.gecici', b['kimlik'])
    os.makedirs(cikti, exist_ok=True)
    mp4 = os.path.join(cikti, f"{b['kimlik']}.mp4")
    sure = motor.uret(b, sesler, gecici, mp4)
    subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-ss', '0.5', '-i', mp4, '-frames:v', '1', '-vf', 'scale=540:960',
                    '-q:v', '4', os.path.join(cikti, f"{b['kimlik']}.jpg")], check=True)
    kareler(mp4, os.path.join(cikti, f"{b['kimlik']}_kareler.jpg"))
    bilgi = {'kimlik': b['kimlik'], 'zaman': b['zaman'], 'baslik': b.get('baslik', ''), 'aciklama': aciklama_metni(b),
             'ilk_yorum': b.get('ilk_yorum', ''), 'sure': round(sure, 2), 'video': f"{b['kimlik']}.mp4"}
    with open(os.path.join(cikti, f"{b['kimlik']}.json"), 'w', encoding='utf-8') as f:
        json.dump(bilgi, f, ensure_ascii=False, indent=2)
    print(f"Hazır: {mp4} ({sure:.1f} sn)")
    return bilgi


def uret_uzun(yol, b, cikti, sahte=False):
    """Yatay (1920x1080) uzun YouTube videosu (bicim='uzun'): reels/dram/yatay.py motoru. Instagram'a gitmez."""
    os.environ['TTS_HIZ'] = str(b.get('hiz', 1.0))
    sesler = [ses.sentezle(m, b['ses'], b.get('stil', ''), sahte) for m in b['satirlar']]
    print(f'Ses hazır: {sum(len(x) for x in sesler) / ses.SR:.0f} sn', flush=True)
    try:
        import skia  # noqa: F401
    except ImportError:
        subprocess.run('sudo apt-get install -y -qq libegl1 libgl1 libgles2 > /dev/null', shell=True, check=False)
    from dram import yatay
    from belgesel import sessizlik_kisalt
    sesler = [sessizlik_kisalt(x, b.get('sus', .55)) for x in sesler]
    os.makedirs(cikti, exist_ok=True)
    kok = os.path.join(cikti, b['kimlik'])
    Z = yatay.uret(b, sesler, os.path.join(KOK, '.gecici', b['kimlik']), kok + '.mp4')
    yatay.kapak(b, kok + '.jpg')
    subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', kok + '.mp4', '-vf', 'fps=1/4,scale=320:180,tile=8x16:padding=4:color=black',
                    '-frames:v', '1', '-q:v', '4', kok + '_kareler.jpg'], check=True)
    dk = lambda t: f'{int(t) // 60}:{int(t) % 60:02d}'
    zaman = '\n'.join(f'{dk(0 if i == 0 else Z.t0[i])} {ad}' for i, ad in b['bolumler_'])
    aciklama = b['aciklama'].replace('{bolumler}', zaman).strip()
    if len(aciklama) > 4900 or len(b['baslik']) > 100:
        raise ValueError('YouTube başlığı ya da açıklaması çok uzun.')
    bilgi = {'kimlik': b['kimlik'], 'zaman': b['zaman'], 'baslik': b['baslik'], 'aciklama': aciklama, 'ilk_yorum': b.get('ilk_yorum', ''),
             'sure': round(Z.toplam, 2), 'video': f"{b['kimlik']}.mp4", 'youtube': b.get('youtube', {}),
             'kelimeler': [[(w, round(Z.t0[i] + a, 2)) for w, a, _ in Z.kel[i][:1]] for i in range(len(Z.kel))]}
    with open(kok + '.json', 'w', encoding='utf-8') as f:
        json.dump(bilgi, f, ensure_ascii=False, indent=2)
    print(f"Hazır: {kok}.mp4 ({Z.toplam:.1f} sn)")
    return bilgi


def uret(yol, cikti, sahte=False):
    global VIDEO, GECICI
    mod = bolum_yukle(yol)
    b = mod.BOLUM
    if b.get('bicim') == 'belgesel':
        return uret_belgesel(yol, b, cikti, sahte)
    if b.get('bicim') == 'dram':
        return uret_dram(yol, b, cikti, sahte)
    if b.get('bicim') == 'uzun':
        return uret_uzun(yol, b, cikti, sahte)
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
