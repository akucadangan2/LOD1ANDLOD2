import json
import os

def bersihkan_data_tanah(input_path, output_path):
    try:
        with open(input_path, 'r', encoding='utf-8') as f:
            data = json.load(f)
            
        for feature in data.get('features', []):
            props = feature['properties']
            props_baru = {}
            
            # 1. Standarisasi NIB (Hapus spasi berlebih)
            nib = props.get('NIB')
            props_baru['NIB'] = str(nib).strip() if nib and nib != 'None' else "-"
            
            # 2. Gabungkan duplikasi atribut Hak Tanah
            hak1 = props.get('TIPE_HAK')
            hak2 = props.get('tipe_hak')
            hak_final = hak2 if (hak2 and str(hak2).strip() != 'None') else hak1
            props_baru['Tipe_Hak'] = str(hak_final).strip() if hak_final and str(hak_final).strip() != 'None' else "-"
            
            # 3. Standarisasi Status
            status = props.get('STATUS')
            props_baru['Status'] = str(status).strip() if status and str(status).strip() != 'None' else "-"
            
            # 4. Standarisasi Luas
            luas = props.get('luas_bidang')
            props_baru['Luas_m2'] = float(luas) if luas else 0.0
            
            # 5. ID Bidang
            props_baru['ID'] = props.get('Id', '-')
            
            # Timpa properties lama dengan yang sudah bersih
            feature['properties'] = props_baru
            
        with open(output_path, 'w', encoding='utf-8') as f:
            # indent=4 membuat JSON tersusun rapi ke bawah, tidak satu baris
            json.dump(data, f, indent=4, ensure_ascii=False)
            
        print(f"Sukses: Data tanah dirapikan -> {output_path}")
        
    except Exception as e:
        print(f"Eror saat merapikan data tanah: {e}")

def bersihkan_data_bangunan(input_path, output_path):
    try:
        with open(input_path, 'r', encoding='utf-8') as f:
            data = json.load(f)
            
        for feature in data.get('features', []):
            props = feature['properties']
            props_baru = {}
            
            # Standarisasi penamaan ID dari OpenStreetMap
            props_baru['OSM_ID'] = props.get('@id', '-')
            props_baru['Building'] = props.get('building', 'yes')
            
            # Timpa properties lama
            feature['properties'] = props_baru
            
        with open(output_path, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=4, ensure_ascii=False)
            
        print(f"Sukses: Data bangunan dirapikan -> {output_path}")
        
    except Exception as e:
        print(f"Eror saat merapikan data bangunan: {e}")

# Tentukan path file input
file_tanah_in = r"E:\lod\data\2_Bidang_Tanah_Update.geojson"
file_bangunan_in = r"E:\lod\data\1_Bangunan_3D_Update.geojson"

# Tentukan path file output (Dibuat file baru agar data asli tidak rusak)
file_tanah_out = r"E:\lod\data\2_Bidang_Tanah_Clean.geojson"
file_bangunan_out = r"E:\lod\data\1_Bangunan_3D_Clean.geojson"

print("Memulai proses pembersihan data...")
bersihkan_data_tanah(file_tanah_in, file_tanah_out)
bersihkan_data_bangunan(file_bangunan_in, file_bangunan_out)
print("Selesai.")