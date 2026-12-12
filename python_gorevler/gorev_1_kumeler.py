'''Görev 1: Kümelerle Temel İşlemler
JSON dosyasindan iki listeyi okur, kümeye çevirir; birleşim, kesişim ve
fark (A-B, B-A) işlemlerini yapar, her işlemin süresini ölçüp sonucu
başka bir JSON dosyasına kaydeder.'''

import json
import time

def dosyadan_oku(dosya_adi):
    #JSON dosyasındaki "A" ve "B" listelerini okuyup kümeye çevirir.
    with open(dosya_adi, "r", encoding="utf-8") as f:
        veri = json.load(f)
    return set(veri["A"]), set(veri["B"])


def sureli_calistir(fonksiyon):
    #Fonksiyonu çalıştırır, (sonuç, geçen süre(sn)) döndürür.
    baslangic = time.perf_counter()
    sonuc = fonksiyon()
    sure = time.perf_counter() - baslangic
    return sonuc, sure


def sirala(kume):
    #Kümeyi JSON'a yazılabilecek sıralı listeye çevirir (küme JSON'a yazılamaz).
    try:
        return sorted(kume)
    except TypeError:          # karışık türler (sayı + yazı) sıralanamaz
        return list(kume)


def main():
    dosya_adi = input("Girdi JSON dosyasının adı (örn. girdi.json): ").strip()

    try:
        a, b = dosyadan_oku(dosya_adi)
    except FileNotFoundError:
        print(f"Hata: '{dosya_adi}' dosyası bulunamadı.")
        return
    except json.JSONDecodeError:
        print("Hata: Dosya geçerli bir JSON değil.")
        return
    except KeyError as e:
        print(f"Hata: JSON içinde {e} anahtarı yok. 'A' ve 'B' listeleri gerekli.")
        return
    except TypeError:
        print("Hata: 'A' ve 'B' düz değerlerden oluşan listeler olmalı.")
        return

    print(f"A kümesi: {sirala(a)}")
    print(f"B kümesi: {sirala(b)}\n")

    islemler = {
        "birlesim": lambda: a | b,
        "kesisim": lambda: a & b,
        "fark_A_B": lambda: a - b,
        "fark_B_A": lambda: b - a,
    }

    sonuclar = {}
    for ad, fonksiyon in islemler.items():
        sonuc, sure = sureli_calistir(fonksiyon)
        sonuclar[ad] = {"sonuc": sirala(sonuc), "sure_sn": sure}
        print(f"{ad:<10}: {sirala(sonuc)}  (süre: {sure:.9f} sn)")

    cikti_adi = input("\nSonuçların yazılacağı dosya (boş bırakırsan sonuc.json): ").strip()
    if cikti_adi == "":
        cikti_adi = "sonuc.json"

    with open(cikti_adi, "w", encoding="utf-8") as f:
        json.dump(sonuclar, f, ensure_ascii=False, indent=2)
    print(f"Sonuçlar '{cikti_adi}' dosyasına kaydedildi.")

if __name__ == "__main__":
    main()
