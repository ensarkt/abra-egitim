# set(küme): sırasızdır ve tekrar eden eleman yok

sayilar = {1, 2, 2, 3, 3, 3}
print("Tekrarlar otomatik atıldı:", sayilar)

sayilar.add(10)
sayilar.discard(99)     # yoksa hata VERMEZ (remove yoksa hata verir)
print("Güncel:", sayilar)

a = {1, 2, 3}
b = {3, 4, 5}
print("Birleşim (a | b):", a | b)
print("Kesişim  (a & b):", a & b)
print("Fark     (a - b):", a - b)

bos_set = set()          # {} yazarsam boş sözlük olur
print("type(bos_set):", type(bos_set), "| type({}):", type({}))
