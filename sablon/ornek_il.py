"""ŞABLON (Plaka Plaka Türkiye, 2. sürüm "belgesel" biçimi). Kopyala: bolumler/YYYY-AA-GG_1800_ilNN_<ascii>.py
Gerçek örnek: bolumler/2026-12-10_1800_il07_antalya.py

NEDEN BÖYLE (araştırma özeti, README'de kaynaklarıyla):
- İzleyici ilk 3 sn'de karar veriyor → 0. karede güçlü fotoğraf + 5-8 kelimelik kanca yazısı, ses 0,1 sn'de başlar.
- 30 sn en zayıf süre; 45-60 sn daha çok izleniyor → hedef 50-60 sn (~260-300 hece).
- Görüntü her 1,5-3 sn'de değişmeli → her bilgiye 2-4 görsel (fotoğraf / Konum iğnesi). Uzun çekimler motor tarafından
  otomatik yakın plana kesilir.
- Sesi kapalı izleyenler için kelime kelime altyazı otomatik. Geçişler sert kesme; efekt yok.
- En güçlü bilgi en sona (açık döngü): kanca onu vaat eder, ortada "Ama asıl sürpriz sonda." ile tekrar kancalanır.
- Kapanış: il adına göre "…lı bir arkadaşına gönder" (paylaşım = en güçlü sinyal) + yarınki il.

YAZIM KURALLARI
1. vuruslar: 1 kanca + 1 harita + 5 bilgi + 1 kapanış (8 vuruş). Bilgi vuruşları 1-2 cümle.
2. Kanca: soru / çelişki / şaşırtıcı iddia; cevap son bilgide verilir. kanca=[2 satır, 2-3 kelime] *vurgulu* kelime.
   Kanca yazısı y=960'ta durur; fotoğrafın öznesi üst yarıda olsun (kanca_y ile değiştirilebilir).
3. Harita vuruşu: "Plaka sıfır yedi: Antalya. İşte bilmediğin beş şey." (il adı plaka damgasının anı).
4. Bilgi vuruşları "Bir.", "İki."… diye başlar; baslik = 2-4 kelime; sayi = varsa çarpıcı sayı (sayarak gelir).
5. Sayıları metinde YAZIYLA yaz (seslendirme doğru okusun), Sayi(...) ve açıklamada rakamla.
6. kel='kelime': o görsel, kelime söylenince başlar. Kelime metinde birebir geçmeli (ekleriyle: 'Demre’de').
7. Fotoğraflar Wikimedia Commons'tan, dosya adıyla (File:...). Aday bulmak için README > "Fotoğraf seçimi".
   odak=(x, y): kameranın yaklaştığı nokta (0-1). Portre (dikey) fotoğraflar en iyi sonucu verir.
8. Konum('Yer', enlem, boylam): il haritasında iğne. Bir bilgide en fazla bir tane; ekranda ≥1,2 sn kalmalı.
9. Bilgileri güvenilir kaynaktan doğrula; kesin olmayanı "rivayete göre" diye anlat. Gerçek kişinin yapay zekâ görseli yok.
10. ses/stil/hiz aşağıdaki gibi kalsın (bütün iller aynı ses). Açıklamada en fazla 5 etiket.
"""
from belgesel import *

ANA = 'File:Ornek ana fotograf.jpg'
FOTO1 = 'File:Ornek 1.jpg'
FOTO2 = 'File:Ornek 2.jpg'

BOLUM = dict(
    kimlik='ornek_il',
    zaman='2030-01-01 18:00',
    baslik='NN İl: kanca cümlesi',
    bicim='belgesel',
    ses='Charon',
    hiz=1.08,
    stil='Read like a curious, energetic documentary narrator:',
    plaka='07',
    il='Antalya',
    renk='#FFB13B',
    sonraki=('08', 'Artvin'),
    vuruslar=[
        Vurus('Noel Baba aslında Antalyalı mı? Cevabı videonun sonunda.',
              kanca=['NOEL BABA', '*ANTALYALI MI?*'],
              gorsel=[Foto(ANA, odak=(0.55, 0.32), zoom=(1.0, 1.14))]),
        Vurus('Plaka sıfır yedi: Antalya. İşte bilmediğin beş şey.',
              harita=True,
              gorsel=[Foto(FOTO1, kel='İşte')]),
        Vurus('Bir. Düden Şelalesi, kırk metre yükseklikten doğrudan Akdeniz’e dökülüyor.',
              baslik='Denize dökülen şelale',
              gorsel=[Foto(FOTO1), Foto(FOTO2, kel='doğrudan')],
              sayi=Sayi(40, 'metreden doğrudan denize', kel='kırk', sonek=' m')),
        # ... İki, Ama asıl sürpriz sonda. Üç, Dört ...
        Vurus('Ve beş. … (kancanın cevabı)',
              baslik='…',
              gorsel=[Foto(ANA), Konum('Demre', 36.2453, 29.9853, kel='Demre’de')]),
        Vurus('Antalyalı bir arkadaşına gönder, bakalım biliyor mu? Yarın plaka sıfır sekiz: Artvin.',
              kapanis=True, gorsel=[Foto(FOTO2)]),
    ],
    aciklama='''Kanca sorusu? 🎅 Plaka 07: Antalya!

1️⃣ …
2️⃣ …

Antalyalı bir arkadaşına gönder 📤
Yarın: Plaka 08 Artvin. Takip et: @hertelden.60snbilgi''',
    etiketler=['#antalya', '#konu', '#plakaplakatürkiye', '#türkiye', '#hertelden'],
    ilk_yorum='Antalya’da en sevdiğin yer neresi?',
)
