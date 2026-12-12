# GÖREV 1: Kümelerle temel işlemler
# JSON dosyasından iki sayı listesi okur, kümeye çevirir, birleşim/kesişim/fark
# işlemlerini yapar, her işlemin süresini ölçüp sonucu sonuc.json'a yazar.

import json
import time


def main():
    dosya_adi = input("JSON dosyasının adı: ").strip()

    # 1) Dosyayı oku, iki listeyi kümeye çevir
    try:
        with open(dosya_adi, "r", encoding="utf-8") as f:
            veri = json.load(f)

        # {"A": [...], "B": [...]} de olur, [[...], [...]] de olur
        listeler = list(veri.values()) if isinstance(veri, dict) else veri
        A = set(listeler[0])
        B = set(listeler[1])
    except FileNotFoundError:
        print("Hata: dosya bulunamadı.")
        return
    except (json.JSONDecodeError, IndexError, TypeError):
        print("Hata: dosyada iki sayı listesi olmalı.")
        return

    # 2) İşlemler: isim -> çalıştırılacak mini fonksiyon (lambda)
    islemler = {
        "birlesim": lambda: A | B,
        "kesisim": lambda: A & B,
        "fark_A_B": lambda: A - B,
        "fark_B_A": lambda: B - A,
    }

    # 3) Her işlemi çalıştır, süresini ölç
    sonuclar = {}
    for ad, islem in islemler.items():
        baslangic = time.perf_counter()
        sonuc = islem()
        sure = time.perf_counter() - baslangic

        sonuclar[ad] = {"sonuc": sorted(sonuc), "sure_sn": sure}
        print(f"{ad}: {sorted(sonuc)} (süre: {sure:.9f} sn)")

    # 4) Sonuçları başka bir JSON dosyasına yaz
    with open("sonuc.json", "w", encoding="utf-8") as f:
        json.dump(sonuclar, f, indent=2)
    print("Sonuçlar sonuc.json dosyasına kaydedildi.")


if __name__ == "__main__":
    main()
