#NIM : 22615060
#Nama : Rayhan Ode
#kelas : 1/B

nama = input("Nama :")
nim = input(str("nim:"))
kelas = input("Kelas :")

nama = nama.upper().title()
kelas = kelas.strip().upper()

kode = kelas + "-" + nim[-3:]

print("\n=== KARTU PESERTA ===")
print(f"{'Nama':<15}: {nama}")
print(f"{'NIM':<15}: {nim}")
print(f"{'Kelas':<15}: {kelas}")
print(f"{'Kode Peserta':<15}: {kode}")

