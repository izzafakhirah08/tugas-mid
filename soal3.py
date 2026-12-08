# Soal 3 - Rekap Nilai Praktikum

# Data nilai mahasiswa
data = [
    ("rispa", 85, 90),
    ("nurul", 70, 80),
    ("hikma", 60, 78)
]

total = 0

print("========== REKAP NILAI PRAKTIKUM ==========")
print(f"{'Nama':<12}{'Tugas':>8}{'Kuis':>8}{'Akhir':>10}")
print("-------------------------------------------")

# Memproses setiap data menggunakan for
for nama, tugas, kuis in data:
    akhir = (0.6 * tugas) + (0.4 * kuis)
    total += akhir

    print(f"{nama:<12}{tugas:>8}{kuis:>8}{akhir:>10.2f}")

# Menghitung rata-rata
rata = total / len(data)

print("-------------------------------------------")
print(f"Rata-rata nilai kelas: {rata:.2f}")
print("===========================================")
