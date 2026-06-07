import json

def cek_header_geojson(filepath):
    try:
        # Menggunakan encoding utf-8 untuk menghindari error pembacaan karakter
        with open(filepath, 'r', encoding='utf-8') as f:
            data = json.load(f)
            
        if 'features' in data and len(data['features']) > 0:
            # Mengambil properties dari fitur pertama sebagai sampel
            properties = data['features'][0]['properties']
            
            print(f"=== File: {filepath} ===")
            print("Header (Atribut):")
            for key in properties.keys():
                print(f" - {key}")
                
            print("\nContoh Data (Fitur 1):")
            for key, value in properties.items():
                print(f" {key}: {value}")
            print("=" * 50 + "\n")
        else:
            print(f"File {filepath} kosong atau tidak memiliki struktur 'features'.\n")
            
    except FileNotFoundError:
        print(f"Error: File tidak ditemukan di path {filepath}\n")
    except json.JSONDecodeError:
        print(f"Error: File {filepath} bukan format JSON/GeoJSON yang valid.\n")
    except Exception as e:
        print(f"Terjadi kesalahan pada {filepath}: {e}\n")

# Path file menggunakan raw string (r"") agar backslash terbaca dengan benar di Windows
file_bangunan = r"E:\lod\data\1_Bangunan_3D_Update.geojson"
file_tanah = r"E:\lod\data\2_Bidang_Tanah_Update.geojson"

cek_header_geojson(file_bangunan)
cek_header_geojson(file_tanah)