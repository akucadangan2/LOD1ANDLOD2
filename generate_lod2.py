import geopandas as gpd
import json
from pyproj import Transformer

def generate_lod2():
    file_input  = r"E:\lod\data\1_Bangunan_3D_Final.geojson"
    file_tembok = r"E:\lod\data\1_Bangunan_LOD2_Tembok.geojson"
    file_atap   = r"E:\lod\data\1_Bangunan_LOD2_Atap.json"

    TINGGI_TEMBOK = 3.0
    TINGGI_ATAP   = 3.5   # lebih tinggi agar segitiga terlihat jelas

    print("Membaca data...")
    gdf = gpd.read_file(file_input)
    gdf = gdf.to_crs(epsg=32748)  # UTM 48S — meter

    tr = Transformer.from_crs('EPSG:32748', 'EPSG:4326', always_xy=True)

    fitur_tembok = []
    fitur_atap   = []
    total = len(gdf)

    print(f"Memproses {total} bangunan...")
    for idx, baris in gdf.iterrows():
        geom = baris['geometry']
        if not geom or geom.is_empty:
            continue

        props = {k: (str(v) if v is not None else '-')
                 for k, v in baris.items() if k != 'geometry'}

        # ── 1. TEMBOK ─────────────────────────────────────────
        t = baris.copy()
        t['ketinggian_bawah'] = 0.0
        t['ketinggian_atas']  = TINGGI_TEMBOK
        t['bagian']           = 'tembok'
        fitur_tembok.append(t)

        # ── 2. SISI ATAP SEGITIGA 3D ──────────────────────────
        rings = []
        if geom.geom_type == 'Polygon':
            rings = [list(geom.exterior.coords)]
        elif geom.geom_type == 'MultiPolygon':
            rings = [list(g.exterior.coords) for g in geom.geoms]

        for ring in rings:
            closed = ring[0] == ring[-1]
            n = len(ring) - 1 if closed else len(ring)
            if n < 3:
                continue

            # Centroid = puncak atap (dalam UTM)
            cx = sum(ring[i][0] for i in range(n)) / n
            cy = sum(ring[i][1] for i in range(n)) / n
            zBase = TINGGI_TEMBOK
            zTop  = TINGGI_TEMBOK + TINGGI_ATAP

            # Konversi centroid ke WGS84
            apex_lng, apex_lat = tr.transform(cx, cy)

            for i in range(n):
                ax, ay = ring[i][0],       ring[i][1]
                bx, by = ring[(i+1)%n][0], ring[(i+1)%n][1]

                # Konversi dua titik alas ke WGS84
                a_lng, a_lat = tr.transform(ax, ay)
                b_lng, b_lat = tr.transform(bx, by)

                # Segitiga 3D: alas di zBase, puncak di zTop
                triangle = [
                    [a_lng, a_lat, zBase],
                    [b_lng, b_lat, zBase],
                    [apex_lng, apex_lat, zTop],
                ]
                fitur_atap.append({
                    "polygon": triangle,
                    "props": props
                })

        if idx % 200 == 0:
            print(f"  {idx}/{total}")

    # ── Simpan tembok GeoJSON ──────────────────────────────────
    gdf_tembok = gpd.GeoDataFrame(fitur_tembok, crs=gdf.crs)
    gdf_tembok = gdf_tembok.to_crs(epsg=4326)
    gdf_tembok.to_file(file_tembok, driver='GeoJSON')
    print(f"Tembok: {file_tembok}")

    # ── Simpan atap JSON ───────────────────────────────────────
    with open(file_atap, 'w') as fp:
        json.dump(fitur_atap, fp)
    print(f"Atap  : {file_atap} ({len(fitur_atap)} segitiga)")
    print("Selesai!")

if __name__ == '__main__':
    generate_lod2()