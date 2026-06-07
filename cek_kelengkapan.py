import json
from collections import Counter

def cek_kelengkapan_data(filepath):
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            data = json.load(f)
            
        kategori_counts = Counter()
        kombinasi_mentah = Counter()
        
        for feature in data.get('features', []):
            props = feature.get('properties', {})
            
            # Ambil atribut (default '-' jika tidak ada)
            nib = props.get('NIB', '-')
            tipe_hak = props.get('Tipe_Hak', 'Tidak Terdaftar')
            
            # Cek status isi data
            has_nib = nib != '-' and nib is not None and str(nib).strip() != ''
            has_hak = tipe_hak not in ['-', 'Tidak Terdaftar'] and tipe_hak is not None
            is_outside = tipe_hak == 'Tidak Terdaftar'
            
            # 1. Klasifikasi berdasarkan Kelengkapan
            if is_outside:
                kategori = "Di Luar Persil (Tidak Terdaftar)"
            elif has_nib and has_hak:
                kategori = "Data Lengkap (Punya NIB & Tipe Hak)"
            elif has_nib and not has_hak:
                kategori = "Data Sebagian (Punya NIB, tapi Tipe Hak '-')"
            elif not has_nib and has_hak:
                kategori = "Data Sebagian (Punya Tipe Hak, tapi NIB '-')"
            else:
                kategori = "Data Kosong (Di dalam persil, tapi NIB & Hak '-')"
                
            kategori_counts[kategori] += 1
            
            # 2. Rekap Kombinasi Mentah untuk referensi
            kombinasi = f"NIB: {'Ada' if has_nib else '-'} | Hak: {tipe_hak}"
            kombinasi_mentah[kombinasi] += 1

        print("=== Analisis Kelengkapan Data Bidang Tanah ===")
        print("\nDistribusi Kategori:")
        for kat, count in sorted(kategori_counts.items(), key=lambda x: x[1], reverse=True):
            print(f" - {kat}: {count} bangunan")
            
        print("\nRincian Kombinasi (NIB & Hak):")
        for komb, count in sorted(kombinasi_mentah.items(), key=lambda x: x[1], reverse=True):
            print(f" - {komb}: {count} bangunan")

    except Exception as e:
        print(f"Eror saat membaca file: {e}")

# Arahkan ke file hasil spatial join
file_final = r"E:\lod\data\1_Bangunan_3D_Final.geojson"
cek_kelengkapan_data(file_final)