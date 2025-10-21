import os
import csv
import json
import logging

# Setup logging sederhana
logging.basicConfig(level=logging.INFO, format='%(levelname)s: %(message)s')

# 1. Membuat folder data (jika belum ada)
folder = "data"
if not os.path.exists(folder):
    os.makedirs(folder)
    logging.info("Folder 'data/' berhasil dibuat.")
else:
    logging.info("Folder 'data/' sudah ada, lanjut...")

# 2. Menulis CSV data/presensi.csv
csv_file = os.path.join(folder, "presensi.csv")

data_presensi = [
    {"nim": "2023001", "nama": "isan", "hadir_uts": 1},
    {"nim": "2023002", "nama": "ana", "hadir_uts": 0},
    {"nim": "2023003", "nama": "abdillah", "hadir_uts": 1},
    {"nim": "2023004", "nama": "budi", "hadir_uts": 0},
    {"nim": "2023005", "nama": "supri", "hadir_uts": 1}
]

try:
    with open(csv_file, mode="w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=["nim", "nama", "hadir_uts"])
        writer.writeheader()
        writer.writerows(data_presensi)
    logging.info("Data presensi berhasil ditulis ke CSV.")
except Exception as e:
    logging.error(f"Gagal menulis file CSV: {e}")

# 3. Membaca kembali CSV, hitung statistik, dan simpan ke JSON
json_file = os.path.join(folder, "ringkasan.json")

try:
    with open(csv_file, mode="r", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        total = 0
        hadir = 0
        for row in reader:
            total += 1
            hadir += int(row["hadir_uts"])
        persentase = (hadir / total) * 100 if total > 0 else 0

    ringkasan = {
        "total_mahasiswa": total,
        "jumlah_hadir": hadir,
        "persentase_hadir": f"{persentase:.2f}%"
    }

    with open(json_file, mode="w", encoding="utf-8") as file:
        json.dump(ringkasan, file, indent=4)

    logging.info("Ringkasan kehadiran berhasil disimpan ke JSON.")
except Exception as e:
    logging.error(f"Gagal membaca/menulis file: {e}")
