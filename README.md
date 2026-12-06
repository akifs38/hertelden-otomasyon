# hertelden-otomasyon

**@hertelden.60snbilgi** için otomatik Reels hattı:

`bolumler/` içine bölüm dosyası girer → **Gemini** seslendirir → video üretilir → **önizleme** (Releases) → saati gelince **Instagram'a Reels** olarak, açıklama ve hashtag'lerle paylaşılır.

---

## Kurulum (bir kerelik, ~20 dakika)

### 1. Instagram hesabını Profesyonel yap
Instagram → Ayarlar → **Hesap türü ve araçlar** → **Profesyonel hesaba geç** → *İçerik üreticisi*.

### 2. Meta uygulaması ve Instagram anahtarı (IG_TOKEN)
1. [developers.facebook.com](https://developers.facebook.com) → Facebook hesabınla giriş → **My Apps → Create App**.
2. Kullanım durumu: **Manage messaging & content on Instagram** (Instagram API).
3. Uygulama panelinde **Instagram → API setup with Instagram login** bölümüne gir.
4. **App roles → Roles → Add People → Instagram Tester** ile `hertelden.60snbilgi` hesabını ekle.
   Daveti kabul et: instagram.com → Ayarlar → **Uygulamalar ve web siteleri → Test kullanıcısı davetleri**.
5. Aynı sayfada hesabın yanındaki **Generate token** → Instagram ile giriş → izinleri onayla → çıkan uzun anahtarı kopyala.

> Kendi hesabın için App Review gerekmez. Anahtar 60 gün geçerli; her pazartesi otomatik yenilenir.
> İlk yorumun otomatik yazılması için `instagram_business_manage_comments` izni de gerekir; yoksa video yine paylaşılır.

### 3. Gemini anahtarı (GEMINI_API_KEY)
[aistudio.google.com/apikey](https://aistudio.google.com/apikey) → **Create API key** → kopyala.
Ücretsiz kota düşük olabilir; günlükte `HTTP 429` görürsen AI Studio'da faturalandırmayı aç.

### 4. GitHub ayarları
Repo → **Settings → Secrets and variables → Actions**

| Tür | Ad | Değer |
|---|---|---|
| Secret | `IG_TOKEN` | 2. adımdaki anahtar |
| Secret | `GEMINI_API_KEY` | 3. adımdaki anahtar |
| Secret | `GH_PAT` | (önerilir) aşağıya bak |
| Variable | `TTS_SES` | AI Studio'da seçtiğin ses, ör. `Kore` |

**GH_PAT:** github.com → Settings → Developer settings → **Fine-grained tokens** → *Only select repositories*: bu repo → Permissions: **Secrets: Read and write**. Bu sayede yenilenen Instagram anahtarı kendiliğinden kaydedilir.

**Pages:** Settings → **Pages** → Source: **GitHub Actions**.

### 5. Deneme
**Actions → Yayınla → Run workflow** (*kuru* işaretli kalsın) → Run.
Günlükte `Instagram hesabı: @hertelden.60snbilgi` ve `Video yayında: …` satırlarını görüyorsan her şey hazır. Bu deneme Instagram'a hiçbir şey göndermez.

---

## Günlük kullanım

| Ne | Nasıl |
|---|---|
| **Önizleme izle** | Repo ana sayfası → sağda **Releases**. Her bölüm: video + açıklama + hashtag'ler. Telefondan izlenir. |
| **Beğenmedin mi?** | Paylaşım saatinden önce `bolumler/` içindeki dosyayı sil ya da düzelt. Düzeltirsen video yeniden üretilir. |
| **Acil durdur** | Settings → Variables → `YAYIN_DURDUR` = `1` (devam için sil). |
| **Hemen paylaş** | Actions → Yayınla → Run workflow → *kuru* kapalı, *hemen* açık. |

**Saatler:** Akış her gün 11:47 ve 19:47'de başlar, videoyu tam **12:30** ve **20:30**'da paylaşır. GitHub zamanlayıcısı yoğunlukta birkaç dakika gecikebilir.

Paylaşılan video, önizlemede gördüğün videonun aynısıdır. Bölüm dosyası sonradan değiştiyse video yeniden üretilir.

## Ayarlar (Variables)
- `TTS_SES`: Gemini sesi (Kore, Puck, Charon, Aoede…). Değişirse sesler baştan üretilir.
- `TTS_HIZ`: Konuşma hızı. `1.0` normal, `1.1` %10 hızlı. API'yi tekrar çağırmaz, önizlemeyi yeniler.
- `TTS_STIL`: Okuma tarzı talimatı, ör. `Enerjik ve samimi bir anlatıcı gibi oku:`
- `YAYIN_DURDUR`: `1` ise hiçbir şey paylaşılmaz.
- `ILK_YORUM`: `0` ise ilk yorum yazılmaz.

## Bölüm yazım kuralları (kanca)
İzleyici ilk 2–3 saniyede karar veriyor. Her yeni bölüm `sablon/ornek_bolum.py`'deki kurallara uyar:
- 1. cümle **soru ya da şok bilgiyle** başlar, plaka sonra söylenir ("Nuh’un Gemisi bu dağda mı? Plaka sıfır dört: Ağrı!").
- **0. saniyede** büyük kanca yazısı + en güçlü görsel ekranda; plaka sesle birlikte küçük çıkar (`kanca_scene`).
- Kancanın cevabı videoda verilir. En fazla 6 sahne, hedef **30–35 sn**.
- Ses: Puck, hız 1.12.

## Klasörler
- `bolumler/`: Yayın sırasındaki bölümler. Dosya adı: `YYYY-AA-GG_SSDD_kimlik.py`.
- `sablon/ornek_bolum.py`: Yeni bölüm şablonu.
- `reels/`: Çizim ve video motoru.
- `araclar/`: Seslendirme, üretim, sıra, Instagram ve anahtar yenileme.
- `onbellek/ses/`: Üretilmiş sesler. Aynı cümle için API ikinci kez çağrılmaz.
- `yayinlananlar.json`: Paylaşılan bölümlerin kaydı.

## Bilgisayarda deneme
```bash
pip install -r requirements.txt   # ffmpeg de gerekli
python araclar/uret.py bolumler/2026-12-07_2030_il01_adana.py --cikti cikti --sahte-ses
```

## Notlar
- Repo herkese açık olduğu için bölüm metinleri ve önizlemeler de açıktır. Anahtarlar (Secrets) asla görünmez.
- Yazı tipleri SIL Open Font License ile dağıtılır (`fonts/OFL-*.txt`).
