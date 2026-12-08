nama = "Izza Fakhirah b"
nim = 22615038

# Soal 1 - Kartu Peserta Praktikum

# Data masukan
nama = input("Masukkan nama: ")
nim = input("Masukkan NIM: ")
kelas = input("Masukkan kelas: ")

# Membersihkan dan mengubah format data
nama = nama.strip().title()
kelas = kelas.strip().upper()

# Membuat kode peserta
kode = kelas + "-" + nim[-3:]

# Menampilkan kartu peserta
print("\n===== KARTU PESERTA PRAKTIKUM =====")
print(f"Nama         : {nama}")
print(f"NIM          : {nim}")
print(f"Kelas        : {kelas}")
print(f"Kode Peserta : {kode}")
print("===================================")
