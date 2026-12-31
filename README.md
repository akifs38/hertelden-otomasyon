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

**Saatler:** 18 Aralık 2026'dan beri il bölümleri her gün **12:00**'de, animasyon hikâyeler **18:00**'de paylaşılır (Reels + hikaye). Planlı görev 11:40'ta tetikler; GitHub zamanlayıcısı (11:47, 12:11) yedektir ve yoğunlukta gecikebilir.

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
- **Süre 60 sn'yi geçmesin:** daha uzun video Reels olur ama Instagram hikâye olarak kabul etmiyor. Ölçü: Sulafat, hız 1.12, `sus=.28` ile
  ~245 hece ≈ 59,6 sn. Bölüm başına **en fazla ~240 hece** yaz.

**Diziler**

| Dizi | Bölüm | Yayın | Dosyalar |
|---|---|---|---|
| Kırk Metre | 3 | 22–24 Aralık 18:00 | `kirkmetre1-3.py` (+ `ortak.py`, `kisiler.py`, `mekan.py`) |
| Sözün Özü 1: Üç Denizci | 1 | 24 Aralık (elle erken) | `yelken.py` |
| **Her Gün İlk Kez** | 3 | 25–27 Aralık 18:00 | `hergun1-3.py` + `hergun_ortak.py` |

**Her Gün İlk Kez** (aşk + ters köşe): Yusuf her sabah sahildeki çay bahçesine bir papatyayla gelir ve Nermin'le "ilk kez" tanışır.
2. bölümde ters köşe: unutan Yusuf'tur, Nermin 50 yıllık eşiyle yedi yıldır her gün yeniden tanışır. Finalde Yusuf bir sabahlığına
hatırlar ("Günaydın Nermin"), ertesi sabah yine "Ben Yusuf" der. Ölüm, şiddet yok.
- `hergun_ortak.py`: sahil çay bahçesi (gök, deniz, korkuluk, ampuller, çınar), saat/hava renkleri (`sabah`, `bulut`, `sonbahar`, `kis`,
  `aksam`, `ani`), Yusuf ve Nermin (yaşlı/genç; oturan ve ayakta), kareli masa, ince belli çay bardağı, papatya, defter, ceket cebi,
  fotoğraf çerçevesi, bitiş kartı. Hazır çekimler: `iki_kisi` (masa başı), `yakin` (yüz yakın), `bos_masa`, `el_ele`.
- `sesler.py`'ye iki efekt eklendi: `bardak` (çay bardağı tabağa değer), `kalem` (kâğıda yazı).

**Hikâye türü seçimi (25 Aralık 2026 araştırması):** Kendi verimizde Kırk Metre 1–2 68 ve 32 beğeni aldı; il bölümlerinin en
yükseği 23 (izlenme izni olmadığı için beğeni). Dikey mini dizilerde (ReelShort, DramaBox) en çok izlenen tür açık ara **aşk**;
doğaüstü çoğunlukla aşkın içinde (vampir, kurt adam), bilim kurgu için veri yok ve çizimi pahalı. Paylaşım araştırmasına göre
(Berger & Milkman) saf hüzün paylaşmayı azaltır; merak, hayranlık ve gerilim artırır. Kural: **hüzünle aç, sırla merak uyandır,
ters köşe ve içi ısıtan bir sonla bitir.** Sıra: duygusal dram + ters köşe > aşk > (aşkın içinde) doğaüstü > bilim kurgu.

## Uzun yatay YouTube videoları ("uzun" biçimi, 1 Ocak 2027'den itibaren)
Yalnızca YouTube için, 1920x1080, 7–10 dakika. **Instagram sırasına girmez** (dosyalar `bolumler/` dışında). İlk video: `reels/uzun/uz01_hizir.py`
(Hz. Musa ile Hızır). Amaç: Shorts akışındaki süre YouTube'un izlenme saati şartına sayılmıyor, uzun videonunki sayılıyor.
- `reels/uzun/uzNN_<ad>.py`: metin (`satirlar`), bölüm başlıkları, açıklama ({bolumler} yerine zaman damgaları yazılır), YouTube etiketleri.
- `reels/dram/yatay.py`: motor (uzun paragrafta kelime eşleme, altyazı + konuşan etiketi, müzik, kapak). `reels/dram/kissa_sanat.py`: yeniden
  kullanılabilir çizimler (gök, deniz, gemi, şehir, duvar, sandık, harita…). `reels/dram/hizir.py`: bu videonun sahneleri.
- Push edince "Önizleme" videoyu üretir (~35 dk) ve `onizleme-<kimlik>` Release'ine koyar. Çizim değişince dosyadaki `cizim` numarasını artır.
- **Yükleme:** `komut/youtube.txt` içine `uzun <kimlik> <not>` yaz, commit mesajına `[youtube-yukle]` ekle. Kapak da yüklenir; aynı video iki kez yüklenmez.
- **Dini kıssa kuralları:** Peygamberler (ve Hızır) hiçbir karede gösterilmez, gölge olarak bile; bindikleri gemide insan figürü de olmaz.
  Kur'an'da geçen ile hadis/rivayet ayrı söylenir. Kaynaklar açıklamaya yazılır. Meal metni aynen kopyalanmaz.

## Para kazanma (Aralık 2026 araştırması)
Kısaca: Bu boyutta platformdan doğrudan gelir yok; önce takipçi ve izlenme. En yakın kapılar YouTube'un hayran desteği katmanı ve Instagram Hediyeler.

| Platform | Özellik | Şart | Türkiye |
|---|---|---|---|
| YouTube | Hayran desteği (üyelik, Super Thanks, Shopping; reklam payı yok) | 500 abone + 90 günde 3 video + 90 günde **3 milyon** Shorts izlenmesi (ya da 12 ayda 3.000 saat) | Var |
| YouTube | Reklam geliri (YPP) | 1.000 abone + 90 günde **10 milyon** Shorts izlenmesi; 2 adımlı doğrulama, ihtar yok, AdSense | Var |
| YouTube | Reklam geliri, **1 Şubat 2027'den** yeni başvuranlar | 1.000 abone + 90 günde **20 milyon** Shorts izlenmesi (ya da 8.000 saat); Shorts havuzundan pay için 90 günde 10 milyon | Var |
| YouTube | Shorts payı | Ayrılan gelirin %45'i | |
| Instagram | Reels reklam payı / bonus | Yok (yalnızca ABD, Japonya, Kore; davetle) | Yok |
| Instagram | Hediyeler (Gifts) | ~500 takipçi, 18+, profesyonel hesap | Var (Kasım 2023) |
| Instagram | Abonelik | ~10.000 takipçi, 18+ | Var |
| Instagram | İçerik üreticisi pazar yeri (marka iş birliği) | 18+, profesyonel hesap, "ciddi takipçi" | Var (Mayıs 2024) |
| Facebook | İçerik Para Kazanma (reklamlar + Reels + bonus) | Davetle; Profesyonel Pano → Para kazanma'dan ilgi bildirilir | Büyük olasılıkla var |

**Dikkat edilecekler**
- **YouTube "özgün olmayan içerik" kuralı (Temmuz 2025):** "şablonla seri üretilmiş izlenimi veren" yapay zekâ içerikleri ve
  anlatısı zayıf fotoğraf slaytları reklam gelirine alınmıyor. Her il videosu kendi araştırılmış hikâyesiyle, farklı görsellerle
  kalmalı. Özgün animasyon hikâyeler bu açıdan en güvenli içerik.
- **Etiket:** YouTube'da açıkça animasyon/kurgu olan içerik için "değiştirilmiş/sentetik içerik" etiketi gerekmez. Meta, gerçekçi
  yapay zekâ ses/görüntü için "AI info" etiketi istiyor (Gemini sesi bu kapsama girebilir); paylaşımlarda etiketi açmak güvenli taraf.
- **Facebook:** Artvin videosu Facebook'ta ~3.000 izlenme aldı; Profesyonel Pano'dan İçerik Para Kazanma'ya ilgi bildirmek bedava.
  Başka uygulamaların filigranı olan video kullanma (özgün olmayan içerik cezası).
- **Türkiye:** 1 Ağustos 2026'dan beri sponsorlu paylaşımlarda "reklam / iş birliği / sponsorlu içerik" ibaresi zorunlu. Sosyal medya
  gelirleri için GVK 20/B istisnası: gelir bu iş için açılan banka hesabına gelir, banka %15 stopaj keser (ayrıntı için mali müşavir).

Kaynaklar: support.google.com/youtube (13429240, 72851, 12843009, 12504220, 1311392, 14328491), blog.youtube (10 Ağustos 2026),
creators.facebook.com (Gifts 2023, Content Monetization, unoriginal content 2025), help.instagram.com/761121959519495, ticaret.gov.tr.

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
