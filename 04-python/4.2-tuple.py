#tuple liste gibidir ama degistirilemiyor

ogrenci = ("ensar", 19, "ceng")
tek_elemanli = (8,)       # tek elemanlı tuple icin virgul koycan

print("İlk eleman:", ogrenci[0])

ad, yas, bolum = ogrenci       # tuplei degiskenlerine ayirma
print(ad, yas, bolum)

try:
    ogrenci[0] = "Veli"            # degistirmeyi dene
except TypeError as e:             # olmazsa bunu yap
    print("Hata:", e)

# degistirmek icin once lsiteye cevir sonra yine tuple yap
liste_hali = list(ogrenci)
liste_hali[0] = "Veli"
ogrenci = tuple(liste_hali)
print("Yeni tuple:", ogrenci)
