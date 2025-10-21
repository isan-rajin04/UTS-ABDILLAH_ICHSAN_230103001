# Data jadwal per hari (dictionary)
jadwal = {
    "Senin": ["Matematika", "Fisika", "Bahasa Inggris"],
    "Selasa": ["Kimia", "Biologi", "PPKn"],
    "Rabu": ["Sejarah", "Matematika", "Olahraga"],
    "Kamis": ["Ekonomi", "Bahasa Indonesia", "Seni Budaya"],
    "Jumat": ["Fisika", "Kimia", "Prakarya"]
}

# Fungsi untuk menampilkan jadwal hari tertentu
def jadwal_hari(hari):
    """
    Mengembalikan jadwal mata kuliah pada hari yang diminta.
    Jika hari tidak ada, akan menampilkan pesan bahwa jadwal tidak tersedia.
    """
    # Cek apakah hari ada di dictionary jadwal
    if hari in jadwal:
        print(f"Jadwal pada hari {hari}:")
        for mata_kuliah in jadwal[hari]:
            print(f"- {mata_kuliah}")
    else:
        print(f"Jadwal untuk hari {hari} tidak tersedia.")

# Contoh pemakaian
jadwal_hari("Senin")
jadwal_hari("minggu")
