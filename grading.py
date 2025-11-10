# Input nilai
nilai1 = float(input("Masukkan nilai pertama: "))
nilai2 = float(input("Masukkan nilai kedua: "))
nilai3 = float(input("Masukkan nilai ketiga: "))

# Hitung rata-rata
rata_rata = (nilai1 + nilai2 + nilai3) / 3
print("Nilai rata-rata:", rata_rata)

# Tentukan grade berdasarkan range
if 90 <= rata_rata <= 100:
    grade = "A+"
elif 80 <= rata_rata < 90:
    grade = "A"
elif 70 <= rata_rata < 80:
    grade = "B"
elif 60 <= rata_rata < 70:
    grade = "C"
else:
    grade = "D"

print("Grade:", grade)

# nilai_mtk = float(input("masukan nilai matematika: "))
# nilai_sains = float(input("masukan nilai Sains: "))
# nilai_sosial = float(input("masukan nilai Sosial: "))
# nilai_Agama = float(input("masukan nilai Agama: "))

# rata_rata = (nilai_mtk + nilai_sains + nilai_sosial + nilai_Agama) /4

# print("Nilai rata-rata:", rata_rata)

# if rata_rata >= 90 :
#     print("Dan Kamu Mendapatkan predikat", "A")
# elif rata_rata >= 80 : 
#     print("Dan Kamu Mendapatkan predikat", "B")
# elif rata_rata >= 75 : 
#     print("Dan Kamu Mendapatkan predikat", "C")
# elif rata_rata >= 60 : 
#     print("Dan Kamu Mendapatkan predikat", "D")
# else : print("Dan Kamu mendapatkan predikat", "E")