#NIM : 22615060
#Nama : Rayhan Ode
#kelas : 1/B

antrean = ["Andi", "Budi", "Citra"]
nama_baru = "Dinda"
nama_prioritas = "Eko"

antrean.append(nama_baru)
antrean.insert(0, nama_prioritas)
dilayani = antrean.pop(0)

print("Dilayani     :", dilayani)
print("Sisa antrean :", antrean)
print("Jumlah sisa  :", len(antrean))
print("Dua terdepan :", antrean[:2])