# OOP (Nesne Tabanlı Programlama)

class Ogrenci:
    def __init__(self, ad, notu, yas):
        self.ad = ad
        self.notu = notu
        self.yas = yas

    def bilgileri_goster(self):
        print(f"Ad: {self.ad}, Not: {self.notu}, Yaş: {self.yas}")

o1 = Ogrenci("ensar", 60, 19)
o2 = Ogrenci("ahmet", 30, 20)

for ogrenci in [o1, o2]:
    if ogrenci.notu > 50:
        print(f"{ogrenci.ad} dersi geçti.")
    else:
        print(f"{ogrenci.ad} dersi geçemedi.")

    
