# FONKSİYONLAR

def topla(a, b):                 
    return a + b                

def selam(isim, mesaj="Merhaba"):  # mesaj: default parametre
    return f"{mesaj} {isim}"

def toplam_hepsi(*args):     # *args: fazla argümanlar tuple olur
    return sum(args)

def bilgi_yaz(**kwargs):        # **kwargs: isimli argümanlar -> dict
    for k, v in kwargs.items():
        print(k, "=", v)

sayac = 0
def sayaci_artir():
    global sayac       # global dısarıdaki sayac'ı degistirirmemizi saglar
    sayac += 1

print(topla(3, 4))
print(selam("Ali"))
print(selam("Ali", "Selam"))
print("Toplam:", toplam_hepsi(1, 2, 3, 4))
bilgi_yaz(ad="Ali", yas=19)

sayaci_artir()
sayaci_artir()
print("Global sayac:", sayac)
