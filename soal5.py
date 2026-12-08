
# Soal 5 - Arsip Peserta Praktikum

peserta_awal = ["izza", "fadel", "fardan"]
peserta_baru = "susan"

with open("peserta_praktikum.txt", "w", encoding="utf-8") as f:
    f.write("\n".join(peserta_awal) + "\n")

with open("peserta_praktikum.txt", "a", encoding="utf-8") as f:
    f.write(peserta_baru + "\n")

with open("peserta_praktikum.txt", "r", encoding="utf-8") as f:
    print(f.read())
