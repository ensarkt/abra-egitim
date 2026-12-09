# döngüler (for, while)

# enumerate: eleman ve sıra numarasıyla
for i, meyve in enumerate(["elma", "armut", "muz"], start=1):
    print(i, meyve)


# zip: iki listeyi paralel gezmek
isimler = ["Ali", "Ayşe"]
notlar = [80, 90]
for isim, not_ in zip(isimler, notlar):
    print(isim, not_)


# break ve continue
for i in range(1, 8):
    if i == 3:
        continue       
    if i == 6:
        break           
    print(i, end=" ")
print()

# while ve break
sayac = 0
while True:
    sayac += 1
    if sayac == 4:
        break
print("Sayaç:", sayac)


gorevler = ["Kod yaz", "Test et", "Yayinla"]
while gorevler:
    yapilan = gorevler.pop(0)  
    print("Tamamlandı:", yapilan)

