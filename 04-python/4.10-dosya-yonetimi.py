# DOSYA YÖNETİMİ

dosya_adi = "ensar.txt"

# "w": yazma, dosya yoksa oluşturur zaten içinde bir şey varsa İÇİNİ SİLER !!!!
with open(dosya_adi, "w", encoding="utf-8") as f:
    f.write("Birinci satir\n")
    f.write("İkinci satir\n")

# "a": ekleme, mevcut içeriği korur, böyle bir dosya yoksa oluşturur
with open(dosya_adi, "a", encoding="utf-8") as f:
    f.write("Üçüncü satir (eklendi)\n")

# "r": okuma, with bloğu bitince dosya otomatik kapanir
with open(dosya_adi, "r", encoding="utf-8") as f:
    for satir in f:
        print(satir.strip())      # strip() sondaki \n'yi temizler

import os
os.remove(dosya_adi)              # test sonunda dosyayi temizle
