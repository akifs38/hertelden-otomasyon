"""Ses örneklerini Gemini ile yazıya döker: stil talimatı yanlışlıkla okunuyor mu?"""
import base64, glob, json, os, requests
API = 'https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash:generateContent'
out = {}
for yol in sorted(glob.glob('deneme_cikti/ses/*.mp3')):
    veri = base64.b64encode(open(yol, 'rb').read()).decode()
    govde = {'contents': [{'parts': [{'inline_data': {'mime_type': 'audio/mp3', 'data': veri}},
                                     {'text': 'Transcribe this audio exactly, word for word, in its original language. Output only the transcript.'}]}]}
    r = requests.post(API, headers={'x-goog-api-key': os.environ['GEMINI_API_KEY']}, json=govde, timeout=120)
    try:
        out[os.path.basename(yol)] = r.json()['candidates'][0]['content']['parts'][0]['text'].strip()
    except Exception:
        out[os.path.basename(yol)] = f'HATA {r.status_code} {r.text[:200]}'
    print(os.path.basename(yol), '->', out[os.path.basename(yol)])
json.dump(out, open('deneme_cikti/ses/yazi.json', 'w'), ensure_ascii=False, indent=1)
