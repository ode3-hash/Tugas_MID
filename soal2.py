#NIM : 22615060
#Nama : Rayhan Ode
#kelas : 1/B


#Data produk dan harga paket
produk1= ("paket kabel", 25000)
produk2= ("paket sensor", 50000)

jumlah = input(int("jumlah paket yang dibeli:"))

nama, harga = produk
subtotal = harga * jumlah

if subtotal >= 150000:
    diskon = 0.10 * subtotal
else:
    diskon = 0

bayar = subtotal - diskon

print("=== NOTA PEMBELIAN ===")
print(f"{'Nama Paket':<12}: {nama:<15}")
print(f"{'Jumlah':<12}: {jumlah:>15}")
print(f"{'Harga':<12}: {harga:>15.2f}")
print(f"{'Subtotal':<12}: {subtotal:>15.2f}")
print(f"{'Diskon':<12}: {diskon:>15.2f}")
print(f"{'Bayar':<12}: {bayar:>15.2f}")