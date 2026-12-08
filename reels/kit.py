"""Bölüm dosyalarının kullandığı ortak parçalar.

Bir bölüm dosyası `from kit import *` ile başlar, BOLUM sözlüğünü ve kur(T) fonksiyonunu tanımlar.
T (Zaman) her satırın seslendirme süresini bilir; görselleri sesteki kelimeye göre zamanlamak için T.kel() kullanılır.
"""
from videos5 import *  # noqa: F401,F403  (engine, çizimler, plaka, seri kapanışı)
from hikaye import *  # noqa: F401,F403  (Anadolu Efsaneleri)
from hikaye2 import *  # noqa: F401,F403  (Anadolu Efsaneleri: Kız Kulesi)

FPS_ = 30


def _fr(x):
    return round(x * FPS_) / FPS_


class Zaman:
    """Satır başına konuşma süresinden sahne sürelerini ve işaret zamanlarını hesaplar."""

    def __init__(self, konusma, satirlar, bas=0.15, son=0.40, kapanis=1.6, ek=None):
        self.s = list(konusma)
        self.satirlar = list(satirlar)
        self.bas = bas
        ek = ek or {}
        self.d = [_fr(bas + x + son + ek.get(i, 0.0)) for i, x in enumerate(self.s)]
        self.d[-1] = _fr(self.d[-1] + kapanis)
        self.baslangic = []
        t = 0.0
        for x in self.d:
            self.baslangic.append(t)
            t += x
        self.toplam = t

    def oran(self, i, f):
        """i. satırın f oranındaki an (sahne içi saniye)."""
        return self.bas + max(0.0, min(1.0, f)) * self.s[i]

    def kel(self, i, kelime, kayma=-0.15):
        """i. satırda `kelime` söylendiği an (yaklaşık, harf oranına göre)."""
        satir = self.satirlar[i].replace('İ', 'i').replace('I', 'ı').lower()
        k = satir.find(kelime.replace('İ', 'i').replace('I', 'ı').lower())
        if k < 0:
            print(f'UYARI: "{kelime}" {i}. satırda yok; satır başı kullanıldı.')
        f = 0.0 if k < 0 else k / max(1, len(satir))
        return max(0.0, self.oran(i, f) + kayma)

    def son(self, i):
        """i. satırın bittiği an."""
        return self.bas + self.s[i]
