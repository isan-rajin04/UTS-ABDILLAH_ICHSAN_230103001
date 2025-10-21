# ==================================================
# Soal 2 — Input Sederhana & If-Else
# ==================================================

# Meminta input tiga setoran mingguan
a = int(input("Masukkan setoran pertama: "))
b = int(input("Masukkan setoran kedua: "))
c = int(input("Masukkan setoran ketiga: "))

# Cek apakah ada input tidak valid (kurang dari atau sama dengan 0)
if a <= 0 or b <= 0 or c <= 0:
    print("Input tidak valid.")
else:
    total = a + b + c

    # Menentukan kategori total setoran
    if total < 300000:
        print("Rendah")
    elif total < 600000:
        print("Sedang")
    else:
        print("Tinggi")