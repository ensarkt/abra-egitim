# anahtar : deger seklindedir

ogr = {"ad": "ensar", "yas": 19, "bolum": "ceng"}

ogr["not"] = 90          # yeni anahtar ekle
ogr["yas"] = 20          # zaten olan anahtari guncelle
del ogr["bolum"]         # anahtari sil

print("Sözlük:", ogr)

# [] olmayan anahtarda HATA verir!!! ama get() hata vermez
print("get('sehir'):", ogr.get("sehir"))        
print("get('sehir', 'yok'):", ogr.get("sehir", "yok"))   # default olarak girilecek veri

for anahtar, deger in ogr.items():
    print(anahtar, "->", deger)

print("'ad' in ogr:", "ad" in ogr)   # anahtarda arar , değerde değil
