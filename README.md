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

**Saatler:** 18 Aralık 2026'dan beri il bölümleri her gün **12:00**'de paylaşılır (Reels + hikaye). Planlı görev 11:40'ta tetikler; GitHub zamanlayıcısı (11:47, 12:11) yedektir ve yoğunlukta gecikebilir.

Paylaşılan video, önizlemede gördüğün videonun aynısıdır. Bölüm dosyası sonradan değiştiyse video yeniden üretilir.

## İstatistik
"İstatistik" iş akışı her gün 21:37'de paylaşılan videoların izlenme, erişim, beğeni, gönderme, kaydetme ve ortalama izlenme süresini
Instagram'dan okur ve `veri/istatistik.json` dosyasına yazar (`araclar/istatistik.py`). Yalnızca okur; hiçbir şey paylaşmaz.

## YouTube Shorts
Instagram paylaşımı bitince "YouTube" iş akışı aynı videoyu Shorts olarak yükler (`araclar/youtube.py`). Yüklenenler `veri/youtube.json`'da
tutulur, 22 Aralık 2026 16:00'dan önce paylaşılan eski videolar yüklenmez. Üç sır eklenene kadar hiçbir şey yapmaz:

| Secret | Nereden |
|---|---|
| `YT_CLIENT_ID`, `YT_CLIENT_SECRET` | Google Cloud → proje → *YouTube Data API v3* açık → **Google Auth Platform → Clients → Web application**; yönlendirme adresi `https://developers.google.com/oauthplayground` |
| `YT_REFRESH_TOKEN` | developers.google.com/oauthplayground → ⚙️ *Use your own OAuth credentials* → izinler `youtube.upload` ve `youtube.readonly` |

Kontrol: Actions → YouTube → Run workflow (*kuru* işaretli) → günlükte kanal adı görünmeli.

## Ayarlar (Variables)
- `TTS_SES`: Gemini sesi (Kore, Puck, Charon, Aoede…). Değişirse sesler baştan üretilir.
- `TTS_HIZ`: Konuşma hızı. `1.0` normal, `1.1` %10 hızlı. API'yi tekrar çağırmaz, önizlemeyi yeniler.
- `TTS_STIL`: Okuma tarzı talimatı, ör. `Enerjik ve samimi bir anlatıcı gibi oku:`
- `YAYIN_DURDUR`: `1` ise hiçbir şey paylaşılmaz.
- `ILK_YORUM`: `0` ise ilk yorum yazılmaz.

## Plaka Plaka Türkiye: 2. sürüm ("belgesel" biçimi, 10 Aralık 2026'dan itibaren)
İl bölümleri artık `reels/belgesel.py` ile üretilir. Şablon: `sablon/ornek_il.py`, örnek: `bolumler/2026-12-10_1800_il07_antalya.py`.

**Neden değişti?** Eski videolar 30–35 sn'de çok az şey anlatıyordu; düz arka plan + küçük çizimler, her geçişte "whoosh",
hızlandırılmış ses ve cümle aralarında yükselen müzik vardı. Araştırma özeti (Instagram/Mosseri açıklamaları,
Buffer 2,7 milyon ve Socialinsider 9,8 milyon Reels verisi, içerik üreticisi kaynakları):

| Konu | Kural | Kaynak |
|---|---|---|
| Sıralama | En önemli sinyaller: izlenme süresi, beğeni/erişim, **gönderme/erişim** (yeni kitle için en önemlisi) | Mosseri, Ocak 2025 |
| Kanca | İlk 3 sn belirleyici; 0. karede güçlü görsel + 5–8 kelimelik yazı; ses hemen başlar; logo/giriş yok | Instagram, 2025–26 |
| Süre | 30 sn en zayıf; 45–60 sn en çok izlenen. Hedef **50–60 sn** | Socialinsider, Buffer 2026 |
| Tempo | Görüntü her **1,5–3 sn**'de değişir; 4 sn'den uzun sabit kare yok | OpusClip, editör kaynakları |
| Geçiş | Sert kesme; süslü geçiş ve sürekli "whoosh" ucuz görünür | Instagram Edits ipuçları |
| Altyazı | Videoların yarısı sessiz izleniyor → kelime kelime altyazı, aktif kelime vurgulu | Mosseri; Captions.ai |
| Ses | Hızlandırma yok/az; müzik sesin **18–24 dB** altında, aralarda pompalamadan | Ses miksaj kaynakları |
| Görsel | Gerçek fotoğraf + harita; foto-gerçekçi yapay zekâ görseli etiketsiz kullanılmaz | Instagram, Aralık 2026 |
| Kapanış | "…lı bir arkadaşına gönder" (gönderme sinyali) + yarınki il; "yorum yaz EVET" gibi tuzak yok | Meta yönergeleri |

**Video yapısı (8 vuruş, ~55–60 sn):**
1. Kanca: 0. karede tam ekran fotoğraf + kanca yazısı.
2. Türkiye haritasından ile uçuş ve plaka damgası, ardından şehir fotoğrafı.
3. Beş bilgi: numaralı başlık, sayı kartı ve 2–4 görsel (fotoğraf / konum iğnesi). Ortada bir yeniden kanca cümlesi var, en güçlü bilgi sonda.
4. Kapanış: arkadaşına gönder çağrısı ve yarınki ilin haritası.

**Ses:** Puck, stil talimatı yok, hız 1.08 (eskiden 1.12). Uzun duraklar otomatik kısaltılır.
**Müzik:** Sakin, davulsuz bir yatak. Efekt yalnızca plaka damgasında ve sayı kartında.

### Fotoğraf seçimi (Wikimedia Commons)
Fotoğraflar `Foto('File:…')` ile istenir. Video üretilirken GitHub Actions indirir, yazar ve lisans bilgisi açıklamanın sonuna
"📷 Görseller: …" satırı olarak eklenir (CC BY/BY-SA şartı). İndirilemeyen fotoğrafın yerine il haritası konur
ve önizleme notunda uyarı çıkar.

Aday bulmak için: `gorsel_istek/istek.txt` dosyasına 1. satıra etiket (ör. `il10_balikesir`), sonraki satırlara kısa
sorgular ("Ayvalık", "Kaz Dağları", "Cunda") yazıp push et. **Görsel ara** iş akışı her sorgu için 12 adaylık bir temas
sayfasını `adaylar-<etiket>` Release'ine koyar (`adaylar.json` içinde tam dosya adları, boyut ve lisans).
Kısa ve yer adı içeren sorgular daha iyi sonuç verir. Dikey (portre) fotoğraflar tam ekranda en iyi görünür.

Önizleme Release'inde videoyla birlikte `<kimlik>_kareler.jpg` (her 2 sn'den bir kare) de bulunur; kontrol için ona bakılır.

## Anadolu Efsaneleri (eski biçim)
**18 Aralık 2026'dan beri durduruldu** (izlenmediği için). Yayınlanmamış bölümler (efs12–efs15) `arsiv/efsaneler/` klasöründe;
geri almak için dosyaları `bolumler/` içine taşımak yeterli.

Efsaneler eski motorla (`kit.py`, `sablon/ornek_bolum.py`) üretilir: 6 sahne, Puck, hız 1.12.
Her sahne geçişindeki otomatik "whoosh" kaldırıldı.
- 1. cümle **soru ya da şok bilgiyle** başlar.
- **0. saniyede** büyük kanca yazısı + en güçlü görsel ekranda.
- Kancanın cevabı videoda verilir.

## Animasyon hikâyeler ("dram" biçimi, 22 Aralık 2026'dan itibaren)
Özgün, kurgu, hüzünlü mini diziler. İlk dizi: **Kırk Metre** (3 bölüm, ~60 sn). Bölüm dosyasında `bicim='dram'`; satırlar seslendirilir,
çizimler `reels/dram/` altında kodla üretilir (Skia), müzik ve efektler de kodla yazılır; hazır görsel ya da kayıt kullanılmaz.
- `motor.py`: zaman çizelgesi, altyazı, ses karışımı, video. `cizim.py`, `kisiler.py`, `mekan.py`, `ortak.py`: çizim parçaları.
- `kirkmetre1.py` … `kirkmetre3.py`: bölümlerin sahneleri (satır başına bir sahne; kelimeye bağlı çekimler, efektler, müzik yoğunluğu).
- Çizim kodu değişince önizleme yenilensin diye bölüm dosyasındaki `cizim` numarasını artır.
- **Süre 60 sn'yi geçmesin:** daha uzun video Reels olur ama Instagram hikâye olarak kabul etmiyor.

## Klasörler
- `bolumler/`: Yayın sırasındaki bölümler. Dosya adı: `YYYY-AA-GG_SSDD_kimlik.py`.
- `sablon/ornek_il.py`: İl bölümü şablonu (belgesel biçimi). `sablon/ornek_bolum.py`: efsane (eski biçim) şablonu.
- `reels/`: Video motorları. `belgesel.py` iller için, diğerleri eski biçim.
- `araclar/`: Seslendirme, üretim, fotoğraf (`gorsel.py`), sıra, Instagram ve anahtar yenileme.
- `veri/turkiye.json`: 81 ilin sınırları (Natural Earth, kamu malı; `araclar/harita_veri.py` ile üretildi).
- `onbellek/ses/`: Üretilmiş sesler. Aynı cümle için API ikinci kez çağrılmaz. Fotoğraflar depoya kaydedilmez.
- `gorsel_istek/istek.txt`: Fotoğraf adayı arama isteği (bkz. "Fotoğraf seçimi").
- `yayinlananlar.json`: Paylaşılan bölümlerin kaydı.

**Gemini ses kotası:** Ücretsiz kotada günlük istek sınırı düşük; kota Türkiye saatiyle 11:00'de sıfırlanır.
Kota dolunca (`HTTP 429`) önizleme o bölümü atlar, diğerlerine devam eder; "Önizleme" iş akışı her gün 12:05'te
eksik önizlemeleri kendiliğinden tamamlar.

## Bilgisayarda deneme
```bash
pip install -r requirements.txt   # ffmpeg de gerekli
python araclar/uret.py bolumler/2026-12-07_2030_il01_adana.py --cikti cikti --sahte-ses
```

## Notlar
- Repo herkese açık olduğu için bölüm metinleri ve önizlemeler de açıktır. Anahtarlar (Secrets) asla görünmez.
- Yazı tipleri SIL Open Font License ile dağıtılır (`fonts/OFL-*.txt`).
