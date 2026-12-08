#NIM : 22615060
#Nama : Rayhan Ode
#kelas : 1/B

data = [("Ayu", 80, 90), ("Budi", 75, 85), ("Citra", 90, 88)]
total = 0

print(f"{'Nama':<10}{'Tugas':>10}{'Kuis':>10}{'Akhir':>10}")

for nama, tugas, kuis in data:
    akhir = 0.60 * tugas + 0.40 * kuis
    total = total + akhir
    print(f"{nama:<10}{tugas:>10.2f}{kuis:>10.2f}{akhir:>10.2f}")

rata = total / len(data)