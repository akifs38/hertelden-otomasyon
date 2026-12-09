"""Türkiye il sınırlarını Natural Earth verisinden (kamu malı) küçük bir JSON'a çevirir. Bir kez çalıştırılır.

Kullanım: python araclar/harita_veri.py <ne_10m_admin_1.geojson> <ne_10m_admin_0.geojson> <ne_10m_lakes.geojson>
Çıktı:    veri/turkiye.json  (koordinatlar km x 10, eşit alanlı olmayan basit izdüşüm: lon0=35, lat0=39)
Kaynak:   https://github.com/nvkelso/natural-earth-vector (Natural Earth, public domain)
"""
import json, math, os, sys
from shapely.geometry import shape, box, mapping
from shapely.ops import unary_union

LON0, LAT0 = 35.0, 39.0
KX = math.cos(math.radians(LAT0)) * 111.32
KY = 110.57
KOK = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))


def izdus(lon, lat):
    return round((lon - LON0) * KX * 10), round(-(lat - LAT0) * KY * 10)


def halkalar(geom, tol):
    g = geom.simplify(tol, preserve_topology=True)
    out = []
    parcalar = [g] if g.geom_type == 'Polygon' else list(getattr(g, 'geoms', []))
    for p in parcalar:
        if p.is_empty or p.geom_type != 'Polygon' or p.area < tol * tol * 4:
            continue
        out.append([v for xy in p.exterior.coords for v in izdus(*xy)])
    return out


def main(adm1, adm0, lakes):
    il = {}
    for f in json.load(open(adm1))['features']:
        p = f['properties']
        if p.get('adm0_a3') != 'TUR':
            continue
        kod = p['iso_3166_2'].split('-')[1]
        g = shape(f['geometry'])
        rp = g.representative_point()
        il[kod] = {'ad': p.get('name_tr') or p['name'], 'p': halkalar(g, 0.004), 'm': izdus(rp.x, rp.y),
                   'b': [*izdus(g.bounds[0], g.bounds[3]), *izdus(g.bounds[2], g.bounds[1])]}
    cerceve = box(8.0, 18.0, 64.0, 60.0)
    komsu = []
    for f in json.load(open(adm0))['features']:
        p = f['properties']
        if p.get('ADM0_A3') == 'TUR':
            continue
        g = shape(f['geometry'])
        if not g.intersects(cerceve):
            continue
        komsu += halkalar(g.intersection(cerceve), 0.025)
    gol = []
    for f in json.load(open(lakes))['features']:
        g = shape(f['geometry'])
        if g.intersects(box(25.5, 35.8, 44.9, 42.2)) and g.area > 0.004:
            gol += halkalar(g, 0.004)
    os.makedirs(os.path.join(KOK, 'veri'), exist_ok=True)
    yol = os.path.join(KOK, 'veri', 'turkiye.json')
    with open(yol, 'w', encoding='utf-8') as f:
        json.dump({'kaynak': 'Natural Earth (public domain)', 'olcek': 'km*10', 'il': il, 'komsu': komsu, 'gol': gol},
                  f, ensure_ascii=False, separators=(',', ':'))
    print(f'{yol}: {len(il)} il, {len(komsu)} komşu parça, {len(gol)} göl, {os.path.getsize(yol) // 1024} KB')


if __name__ == '__main__':
    main(*sys.argv[1:4])
