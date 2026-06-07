import json
import os

def cek_atribut_unik(filepath):
    try:
        # Menyesuaikan penamaan jika path menggunakan backslash
        nama_file = os.path.basename(filepath)
        
        with open(filepath, 'r', encoding='utf-8') as f:
            data = json.load(f)
            
        if not data.get('features'):
            print(f"Tidak ada fitur di dalam {nama_file}")
            return
            
        # Dictionary untuk menampung key dan mengumpulkan variasi valuenya
        atribut_data = {}
        
        for feature in data['features']:
            props = feature.get('properties', {})
            for key, value in props.items():
                if key not in atribut_data:
                    atribut_data[key] = set()
                # Disimpan sebagai string untuk memudahkan pengelompokan set
                atribut_data[key].add(str(value))
                
        print(f"\n=== Analisis Atribut: {nama_file} ===")
        for key, values in atribut_data.items():
            unik_vals = list(values)
            # Jika variasi datanya sedikit (kategori), tampilkan semuanya
            if len(unik_vals) <= 10:
                print(f" - {key}: {unik_vals}")
            # Jika variasinya banyak (seperti ID atau Luas), tampilkan jumlah dan contohnya saja
            else:
                print(f" - {key}: [Ada {len(unik_vals)} variasi data unik. Contoh: {unik_vals[:3]} ...]")
                
    except Exception as e:
        print(f"Eror saat membaca {filepath}: {e}")

# Path ke file yang sudah di-clean
file_tanah = r"E:\lod\data\2_Bidang_Tanah_Clean.geojson"
file_bangunan = r"E:\lod\data\1_Bangunan_3D_Clean.geojson"

cek_atribut_unik(file_tanah)
cek_atribut_unik(file_bangunan)
print("\nSelesai.")