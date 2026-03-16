# Sayı Analiz Programı 

sayilar = []

pozitif_sayilar = []

negatif_sayilar = []

sifir = []

cift_sayilar = []

tek_sayilar = []

# Kullanıcıdan 10 sayı al.

for sayi in range(0,10):
	sayi = int(input("Sayi Giriniz: "))

if sayi > 0:
	pozitif_sayilar.append(sayi)

elif sayi < 0:
	negatif_sayilar.append(sayi)

else:
	sifir.append(sayi)

if sayi % 2 == 0:
	cift_sayilar.append(sayi)

else:
	tek_sayilar.append(sayi)


print("Pozitif Sayilar", pozitif_sayilar)

print("Negatif Sayilar:", negatif_sayilar )

print("Sıfır: ", sifir)

print("Cift Sayilar: ", cift_sayilar)

print("Tek Sayilar: ", tek_sayilar)