meyveler = ["cips", "kola", "cekirdek"]

meyveler.append("biskuvi")        # sona item ekliyor
meyveler.insert(0, "dondurma")     # en basa ekliyor(0.item)
meyveler.remove("cips")        # o degeri siliyor
son = meyveler.pop()            # sondaki itemi siliyor

print("Liste:", meyveler)
print("pop ile alınan:", son)

#[baslangic:bitis:artis] (bitis dahil degil!)
sayilar = [10, 20, 30, 40, 50]
print("İlk 2 eleman:", sayilar[:2])
print("Tersten:", sayilar[::-1])

sayilar.sort(reverse=True) #siralar
print("Sıralı:", sayilar)
