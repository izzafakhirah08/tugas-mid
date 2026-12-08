# Soal 4 - Antrean Konsultasi Mahasiswa

# Data antrean awal
antrean = ["dion", "reski", "agung"]

# Mahasiswa baru
nama_baru = "rehan"
nama_prioritas = "rifat"

# Menambahkan mahasiswa prioritas di depan
antrean.insert(0, nama_prioritas)

# Melayani mahasiswa pertama
dilayani = antrean.pop(0)

# Menampilkan hasil
print("===== ANTREAN KONSULTASI =====")
print("Mahasiswa dilayani :", dilayani)
print("Sisa antrean       :", antrean)
print("Jumlah antrean     :", len(antrean))
print("Dua antrean depan  :", antrean[:2])
print("==============================")
