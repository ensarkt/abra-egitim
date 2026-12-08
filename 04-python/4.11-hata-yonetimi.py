# HATA YÖNETİMİ (try / except / else / finally)

def yas_kontrol(yas):
    if yas < 0 or yas >= 120:
        raise ValueError("Yaş bu değeri alamaz.")   # hatayı kendin fırlat
    return yas

for deger in ["5", "abc", "0"]:
    try:
        sayi = int(deger)
        sonuc = 10 / sayi
    except ValueError:
        print(deger, "-> ValueError: sayı değil")
    except ZeroDivisionError:
        print(deger, "-> ZeroDivisionError: sıfıra bölünemez")
    else:
        print(deger, "-> sonuç:", sonuc)         # sadece hata yoksa çalışır
    finally:
        print("  (finally her durumda çalışır)")

try:
    yas_kontrol(-5) # veya 150 falan da girebiliriz hatayı gormek icin
except ValueError as e:
    print("Yakalanan hata:", e)
