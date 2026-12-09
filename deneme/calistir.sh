set -e
mkdir -p deneme_cikti
python araclar/gorsel.py ara deneme_cikti/adaylar2 \
  "Düden waterfall" \
  "Lower Düden" \
  "Yanartaş" \
  "Chimaera Lycia" \
  "Kumluca greenhouse" \
  "greenhouse Antalya" \
  "Saint Nicholas icon" \
  "Saint Nicholas statue Demre" \
  "Antalya aerial" \
  "Antalya Yivli Minare" || echo "aday arama hatası"
ORNEK_EK=_v2 ORNEK_SESLER=Charon,Puck ORNEK_STIL="Read like a curious, energetic documentary narrator:" python deneme/ses_ornek.py || true
python deneme/yazi_kontrol.py || echo "yazı kontrolü hatası"
