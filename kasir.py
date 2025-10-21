# ==================================================
# Soal 1a — Menjalankan Proyek
# ==================================================
# Perintah shell (ditulis sebagai komentar karena bukan Python code)
# python -m venv venv
# source venv/bin/activate     # (Windows: venv\Scripts\activate)
# pip install "requests==2.*"
# python kasir.py


# ==================================================
# Soal 1b — merapikan Kode
# ==================================================
# Kode sebelum:
# rate=1.1;def hitung(x):return x*rate

# Kode sesudah dirapikan:
rate = 1.1

def hitung(x):
    return x * rate

# Alasan: kode dipisahkan per baris dan diberi spasi agar mudah dibaca
#         serta mengikuti standar PEP8.
# Python butuh (spasi/tab) untuk tahu bahwa return adalah bagian dari fungsi.
