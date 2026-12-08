# nama = izza fakhirah B
# nim = 22615038

# Soal 2 - Nota Pembelian

produk = ("Paket internet", 10000)
jumlah = 5

nama, harga = produk
subtotal = harga * jumlah
diskon = subtotal * 0.10 if subtotal >= 150000 else 0
bayar = subtotal - diskon

print("===== NOTA PEMBELIAN =====")
print(f"Produk   : {nama}")
print(f"Harga    : Rp{harga:.2f}")
print(f"Jumlah   : {jumlah}")
print(f"Subtotal : Rp{subtotal:.2f}")
print(f"Diskon   : Rp{diskon:.2f}")
print(f"Bayar    : Rp{bayar:.2f}")
