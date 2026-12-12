# GÖREV 1: Kümelerle temel işlemler

import json
import time

def main():
    dosya_adi = input("JSON dosyasının adı: ").strip()

    try:
        with open(dosya_adi, "r", encoding="utf-8") as f:
            veri = json.load(f)
            
        listeler = list(veri.values()) if isinstance(veri, dict) else veri
        A = set(listeler[0])
        B = set(listeler[1])
    except FileNotFoundError:
        print("Hata: dosya bulunamadı.")
        return
    except (json.JSONDecodeError, IndexError, TypeError):
        print("Hata: dosyada iki sayı listesi olmalı.")
        return

    islemler = {
        "birlesim": lambda: A | B,
        "kesisim": lambda: A & B,
        "fark_A_B": lambda: A - B,
        "fark_B_A": lambda: B - A,
    }
    
    sonuclar = {}
    for ad, islem in islemler.items():
        baslangic = time.perf_counter()
        sonuc = islem()
        sure = time.perf_counter() - baslangic

        sonuclar[ad] = {"sonuc": sorted(sonuc), "sure_sn": sure}
        print(f"{ad}: {sorted(sonuc)} (süre: {sure:.9f} sn)")

    with open("sonuc.json", "w", encoding="utf-8") as f:
        json.dump(sonuclar, f, indent=2)
    print("Sonuçlar sonuc.json dosyasına kaydedildi.")


if __name__ == "__main__":
    main()
