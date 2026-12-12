"""
Görev 3: Metin Analizi, Kelime Arama ve Değiştirme
Metni (dosyadan ya da elle girilen) analiz eder: kelime sayısı, en sık
kelime, cümle sayısı, ortalama kelime uzunluğu. Kelime arar, istenirse
değiştirir. Sonuçlar ve süreler operation_report.txt dosyasına yazılır.
"""
import re
import time
from collections import Counter

RAPOR = "operation_report.txt"
GUNCEL_METIN = "guncel_metin.txt"


def kucult(metin):
    """Türkçe'ye uygun küçük harfe çevirme (I -> ı, İ -> i)."""
    return metin.replace("I", "ı").replace("İ", "i").lower()


def kelimeleri_ayir(metin):
    """Sadece harflerden oluşan kelimeleri küçük harfle döndürür."""
    return re.findall(r"[^\W\d_]+", kucult(metin))


def analiz_et(metin):
    kelimeler = kelimeleri_ayir(metin)
    cumleler = [c for c in re.split(r"[.!?…]+", metin) if c.strip()]

    if not kelimeler:
        return {"kelime_sayisi": 0, "en_sik_kelime": "-", "en_sik_adet": 0,
                "cumle_sayisi": len(cumleler), "ortalama_uzunluk": 0.0}

    en_sik, adet = Counter(kelimeler).most_common(1)[0]
    ortalama = sum(len(k) for k in kelimeler) / len(kelimeler)
    return {"kelime_sayisi": len(kelimeler), "en_sik_kelime": en_sik,
            "en_sik_adet": adet, "cumle_sayisi": len(cumleler),
            "ortalama_uzunluk": ortalama}


def kelime_deseni(kelime):
    """Tam kelime eşleşmesi, büyük/küçük harf fark etmez."""
    return re.compile(r"\b" + re.escape(kelime) + r"\b", re.IGNORECASE)


def kelime_say(metin, kelime):
    return len(kelime_deseni(kelime).findall(metin))


def kelime_degistir(metin, kelime, yeni):
    """(yeni metin, değiştirilen sayı) döndürür."""
    return kelime_deseni(kelime).subn(lambda eslesme: yeni, metin)


def sureli(fonksiyon, *args):
    baslangic = time.perf_counter()
    sonuc = fonksiyon(*args)
    return sonuc, time.perf_counter() - baslangic


def metni_al():
    yol = input("Metin dosyasının yolu (boş bırakırsan metni kendin yazarsın): ").strip()
    if yol == "":
        return input("Metni yaz: "), "(elle girildi)"
    try:
        with open(yol, "r", encoding="utf-8") as f:
            return f.read(), yol
    except FileNotFoundError:
        print(f"Hata: '{yol}' dosyası bulunamadı.")
        return None, yol


def main():
    metin, kaynak = metni_al()
    if metin is None:
        return
    if metin.strip() == "":
        print("Metin boş, işlem yapılamadı.")
        return

    # 1) Analiz
    analiz, analiz_suresi = sureli(analiz_et, metin)
    print("\n--- ANALİZ ---")
    print(f"Toplam kelime sayısı : {analiz['kelime_sayisi']}")
    print(f"En sık kullanılan    : {analiz['en_sik_kelime']} ({analiz['en_sik_adet']} kez)")
    print(f"Cümle sayısı         : {analiz['cumle_sayisi']}")
    print(f"Ortalama kelime uz.  : {analiz['ortalama_uzunluk']:.2f}")
    print(f"Analiz süresi        : {analiz_suresi:.9f} sn")

    # 2) Arama
    aranan = input("\nAranacak kelime (boş bırakırsan geçilir): ").strip()
    eslesme = 0
    arama_suresi = None
    degisen = 0
    degistirme_suresi = None
    yeni_kelime = None

    if aranan != "":
        eslesme, arama_suresi = sureli(kelime_say, metin, aranan)
        print(f"'{aranan}' {eslesme} kez geçiyor. (süre: {arama_suresi:.9f} sn)")

        # 3) Değiştirme (onayla)
        if eslesme > 0:
            onay = input("Bu kelimeyi değiştirmek ister misin? (e/h): ").strip().lower()
            if onay == "e":
                yeni_kelime = input("Yeni kelime: ").strip()
                (yeni_metin, degisen), degistirme_suresi = sureli(
                    kelime_degistir, metin, aranan, yeni_kelime)
                with open(GUNCEL_METIN, "w", encoding="utf-8") as f:
                    f.write(yeni_metin)
                print(f"{degisen} kelime değiştirildi. Güncel metin '{GUNCEL_METIN}' dosyasına kaydedildi.")
                print(f"Değiştirme süresi: {degistirme_suresi:.9f} sn")

    # 4) Rapor
    with open(RAPOR, "w", encoding="utf-8") as f:
        f.write("METİN İŞLEM RAPORU\n")
        f.write("==================\n")
        f.write(f"Kaynak: {kaynak}\n\n")
        f.write(f"Toplam kelime sayısı     : {analiz['kelime_sayisi']}\n")
        f.write(f"En sık kullanılan kelime : {analiz['en_sik_kelime']} ({analiz['en_sik_adet']} kez)\n")
        f.write(f"Cümle sayısı             : {analiz['cumle_sayisi']}\n")
        f.write(f"Ortalama kelime uzunluğu : {analiz['ortalama_uzunluk']:.2f}\n")
        f.write(f"Analiz süresi            : {analiz_suresi:.9f} sn\n\n")
        if aranan != "":
            f.write(f"Aranan kelime            : {aranan}\n")
            f.write(f"Eşleşme sayısı           : {eslesme}\n")
            f.write(f"Arama süresi             : {arama_suresi:.9f} sn\n")
            if yeni_kelime is not None:
                f.write(f"Yeni kelime              : {yeni_kelime}\n")
                f.write(f"Değiştirilen kelime sayısı: {degisen}\n")
                f.write(f"Değiştirme süresi        : {degistirme_suresi:.9f} sn\n")
            else:
                f.write("Değiştirme yapılmadı.\n")
        else:
            f.write("Arama yapılmadı.\n")
    print(f"\nRapor '{RAPOR}' dosyasına yazıldı.")


if __name__ == "__main__":
    main()
