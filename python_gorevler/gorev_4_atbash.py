"""
Görev 4: Türkçe Karakter Destekli Atbash Şifreleme
Türk alfabesi (29 harf) ters sırayla eşlenir: a<->z, b<->y, c<->v ...
Büyük/küçük harf korunur; boşluk, rakam ve noktalama işaretleri değişmez.
Atbash kendi tersidir: aynı eşleme hem şifreler hem çözer.
"""
import time
from datetime import datetime

KUCUK = "abcçdefgğhıijklmnoöprsştuüvyz"
BUYUK = "ABCÇDEFGĞHIİJKLMNOÖPRSŞTUÜVYZ"

# Her harfin ters sıradaki karşılığı
ESLEME = {}
for alfabe in (KUCUK, BUYUK):
    for i, harf in enumerate(alfabe):
        ESLEME[harf] = alfabe[len(alfabe) - 1 - i]


def atbash(metin):
    """Metindeki her harfi eşlemesine çevirir, diğer karakterlere dokunmaz."""
    return "".join(ESLEME.get(karakter, karakter) for karakter in metin)


def dosya_oku(yol):
    with open(yol, "r", encoding="utf-8") as f:
        return f.read()


def dosya_yaz(yol, icerik):
    with open(yol, "w", encoding="utf-8") as f:
        f.write(icerik)


def rapora_ekle(islem, giris, cikis, sure, rapor_dosyasi="atbash_rapor.txt"):
    zaman = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(rapor_dosyasi, "a", encoding="utf-8") as f:
        f.write(f"[{zaman}] İşlem: {islem} | Giriş: {giris} | "
                f"Çıkış: {cikis} | Süre: {sure:.9f} sn\n")


def islem_yap(islem_adi, varsayilan_cikis):
    giris = input("Okunacak metin dosyası: ").strip()
    cikis = input(f"Yazılacak dosya (boş bırakırsan {varsayilan_cikis}): ").strip()
    if cikis == "":
        cikis = varsayilan_cikis

    try:
        metin = dosya_oku(giris)
    except FileNotFoundError:
        print(f"Hata: '{giris}' dosyası bulunamadı.")
        return

    baslangic = time.perf_counter()
    sonuc = atbash(metin)
    sure = time.perf_counter() - baslangic

    dosya_yaz(cikis, sonuc)
    rapora_ekle(islem_adi, giris, cikis, sure)
    print(f"{islem_adi} tamamlandı. Çıktı: '{cikis}' | Süre: {sure:.9f} sn")


def main():
    while True:
        print("\n--- ATBASH ---")
        print("1) Şifrele   2) Şifre çöz   0) Çıkış")
        secim = input("Seçim: ").strip()
        if secim == "1":
            islem_yap("Şifreleme", "sifreli.txt")
        elif secim == "2":
            islem_yap("Şifre çözme", "cozulmus.txt")
        elif secim == "0":
            break
        else:
            print("Geçersiz seçim.")


if __name__ == "__main__":
    main()
