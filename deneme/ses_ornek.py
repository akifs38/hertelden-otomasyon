"""Aynı cümleyi birkaç Gemini sesiyle, stil talimatlı ve talimatsız seslendirir (karşılaştırma için)."""
import json, os, subprocess, sys
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'araclar'))
import ses

METIN = 'Noel Baba aslında Antalyalı mı? Cevap videonun sonunda. Plaka sıfır yedi: Antalya.'
STIL = os.environ.get('ORNEK_STIL', 'Say in a warm, curious documentary narrator voice, lively but unhurried:')
SESLER = os.environ.get('ORNEK_SESLER', 'Puck,Charon,Sadaltager,Iapetus,Orus,Zephyr').split(',')
out = os.path.join('deneme_cikti', 'ses')
os.makedirs(out, exist_ok=True)
rapor = []
for s in SESLER:
    for etiket, stil in (('stilsiz', ''), ('stilli', STIL)):
        try:
            x = ses._kirp(ses._gemini(METIN, s, stil, os.environ['GEMINI_API_KEY']))
        except Exception as e:
            rapor.append({'ses': s, 'tur': etiket, 'hata': str(e)[:200]})
            continue
        yol = os.path.join(out, f'{s}_{etiket}{os.environ.get("ORNEK_EK", "")}.mp3')
        subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-f', 'f32le', '-ar', str(ses.SR), '-ac', '1', '-i', '-',
                        '-c:a', 'libmp3lame', '-q:a', '3', yol], input=x.astype(np.float32).tobytes(), check=True)
        rapor.append({'ses': s, 'tur': etiket, 'sure': round(len(x) / ses.SR, 2)})
        print(rapor[-1])
json.dump(rapor, open(os.path.join(out, f'rapor{os.environ.get("ORNEK_EK", "")}.json'), 'w'), ensure_ascii=False, indent=1)
