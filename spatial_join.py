import geopandas as gpd

def gabung_atribut_spasial():
    file_tanah = r"E:\lod\data\2_Bidang_Tanah_Clean.geojson"
    file_bangunan = r"E:\lod\data\1_Bangunan_3D_Clean.geojson"
    file_output = r"E:\lod\data\1_Bangunan_3D_Final.geojson"

    print("Membaca data spasial...")
    try:
        gdf_tanah = gpd.read_file(file_tanah)
        gdf_bangunan = gpd.read_file(file_bangunan)
        
        # Pastikan CRS (Sistem Referensi Koordinat) sama
        if gdf_tanah.crs != gdf_bangunan.crs:
            gdf_bangunan = gdf_bangunan.to_crs(gdf_tanah.crs)

        print("Mengeksekusi Spatial Join (Intersects)...")
        # how="left": Bangunan yang tidak berada di atas tanah bersertifikat tetap dipertahankan
        # predicate="intersects": Bangunan akan mengambil atribut tanah yang bersinggungan dengannya
        gdf_joined = gpd.sjoin(gdf_bangunan, gdf_tanah, how="left", predicate="intersects")

        # Jika ada bangunan di luar bidang tanah, set Tipe_Hak menjadi 'Tidak Terdaftar'
        if 'Tipe_Hak' in gdf_joined.columns:
            gdf_joined['Tipe_Hak'] = gdf_joined['Tipe_Hak'].fillna('Tidak Terdaftar')
        
        # Bersihkan kolom sisa dari proses sjoin agar GeoJSON tetap ringan
        if 'index_right' in gdf_joined.columns:
            gdf_joined = gdf_joined.drop(columns=['index_right'])

        print("Menyimpan file GeoJSON baru...")
        gdf_joined.to_file(file_output, driver="GeoJSON")
        print(f"Sukses! Data bangunan final tersimpan di: {file_output}")

    except Exception as e:
        print(f"Terjadi kesalahan: {e}")

if __name__ == "__main__":
    gabung_atribut_spasial()