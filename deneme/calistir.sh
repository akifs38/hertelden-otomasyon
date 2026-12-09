set -e
mkdir -p deneme_cikti
python araclar/gorsel.py ara deneme_cikti/adaylar \
  "Lower Düden waterfall Antalya sea" \
  "Chimaera Yanartaş flames Olympos" \
  "Aspendos theatre" \
  "Saint Nicholas church Demre" \
  "Myra rock tombs Demre" \
  "Antalya greenhouses" \
  "Kaleiçi Antalya harbour" \
  "Hadrian's Gate Antalya" \
  "Antalya Konyaaltı beach cliffs" \
  "Avocado Antalya" || echo "aday arama hatası"
python deneme/ses_ornek.py || echo "ses örneği hatası"
