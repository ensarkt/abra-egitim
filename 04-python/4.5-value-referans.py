# int, str, float, tuple kopyalanır, biri değişince diğeri etkilenmez
x = 10
y = x
y = 20
print("x =", x, "| y =", y, "(x etkilenmedi)")

# list, dict, set -> REFERANS: b = a aynı nesneye ikinci isim vermektir
a = [1, 2, 3]
b = a
b.append(4)
print("a =", a, "| b =", b, "(a da değişti!)")
print("a is b ->", a is b)

# gerçek kopya için .copy() kullanılır
c = a.copy()
c.append(99)
print("a =", a, "(etkilenmedi) | c =", c)
