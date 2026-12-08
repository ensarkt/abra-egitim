# (if / elif / else)

def harf_notu(puan):
    if puan >= 90:
        return "AA"
    elif puan >= 70:
        return "BB"
    elif puan >= 50:
        return "CC"
    elif puan >= 30:
        return "DD"
    else:
        return "FF"

for puan in [95, 75, 55, 20]:
    print(puan, "->", harf_notu(puan))

# iç içe if ve and ile aynısı
yas, ehliyet = 20, True
if yas >= 18 and ehliyet:
    print("Araç kullanabilir!")

# tek satır (ternary)
not_ = 65
durum = "geçti" if not_ >= 50 else "kaldı"
print("Ternary sonucu:", durum)
