set -e
mkdir -p deneme_cikti
python araclar/gorsel.py ara deneme_cikti/adaylar3 \
  "greenhouses Turkey" "Kumluca" "Demre greenhouses" "Finike Antalya" "tomato greenhouse" "avocado fruit" "Antalya" || echo "aday arama hatası"
B=bolumler/2026-12-10_1800_il07_antalya.py
python araclar/uret.py $B --cikti deneme_cikti/video_charon
sed "s/ses='Charon'/ses='Puck'/" $B > bolumler/_puck_antalya.py
python araclar/uret.py bolumler/_puck_antalya.py --cikti deneme_cikti/video_puck
rm bolumler/_puck_antalya.py
