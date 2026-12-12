"""
Görev 2 - SUNUCU: ZeroMQ REP soketi ile kitap işlemlerini yürütür.
Veriler ornek.json dosyasında tutulur. Çalıştırma: python sunucu.py
"""
import json
import os
import zmq

DOSYA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "ornek.json")
PORT = 5555


# ---------- Dosya işlemleri ----------
def yukle():
    """ornek.json yoksa örnek kitaplarla oluşturur."""
    if not os.path.exists(DOSYA):
        veri = {
            "kitaplar": [
                {"ad": "Suç ve Ceza", "yazar": "Dostoyevski", "isbn": "111", "adet": 3, "mevcut": 3},
                {"ad": "Sefiller", "yazar": "Victor Hugo", "isbn": "222", "adet": 2, "mevcut": 2},
                {"ad": "Simyacı", "yazar": "Paulo Coelho", "isbn": "333", "adet": 1, "mevcut": 1},
            ],
            "oduncler": [],
        }
        kaydet(veri)
        return veri
    with open(DOSYA, "r", encoding="utf-8") as f:
        return json.load(f)


def kaydet(veri):
    with open(DOSYA, "w", encoding="utf-8") as f:
        json.dump(veri, f, ensure_ascii=False, indent=2)


# ---------- Yardımcılar ----------
def hata(mesaj):
    return {"basarili": False, "hata": mesaj}


def kitap_bul(veri, isbn):
    for kitap in veri["kitaplar"]:
        if kitap["isbn"] == isbn:
            return kitap
    return None


# ---------- İşlemler ----------
def listele(istek, veri):
    return {"basarili": True, "kitaplar": veri["kitaplar"]}


def ara(istek, veri):
    kelime = str(istek.get("kelime", "")).strip().lower()
    if kelime == "":
        return {"basarili": True, "kitaplar": veri["kitaplar"]}
    sonuc = [k for k in veri["kitaplar"]
             if kelime in k["ad"].lower() or kelime in k["yazar"].lower()]
    return {"basarili": True, "kitaplar": sonuc}


def ekle(istek, veri):
    ad = str(istek.get("ad", "")).strip()
    yazar = str(istek.get("yazar", "")).strip()
    isbn = str(istek.get("isbn", "")).strip()
    adet = istek.get("adet")

    if ad == "" or yazar == "" or isbn == "":
        return hata("Kitap adı, yazar ve ISBN boş olamaz.")
    if not isinstance(adet, int) or adet < 1:
        return hata("Adet 1 veya daha büyük bir tam sayı olmalı.")
    if kitap_bul(veri, isbn) is not None:
        return hata("Bu ISBN ile kayıtlı bir kitap zaten var.")

    veri["kitaplar"].append({"ad": ad, "yazar": yazar, "isbn": isbn,
                             "adet": adet, "mevcut": adet})
    kaydet(veri)
    return {"basarili": True, "mesaj": f"'{ad}' eklendi."}


def odunc_al(istek, veri):
    isbn = str(istek.get("isbn", "")).strip()
    uye = str(istek.get("uye", "")).strip()

    if uye == "":
        return hata("Üye adı boş olamaz.")
    kitap = kitap_bul(veri, isbn)
    if kitap is None:
        return hata("Kitap bulunamadı.")
    if kitap["mevcut"] < 1:
        return hata("Bu kitabın tüm kopyaları ödünçte.")
    for kayit in veri["oduncler"]:
        if kayit["isbn"] == isbn and kayit["uye"] == uye:
            return hata(f"{uye} bu kitabı zaten ödünç almış.")

    kitap["mevcut"] -= 1
    veri["oduncler"].append({"isbn": isbn, "uye": uye})
    kaydet(veri)
    return {"basarili": True, "mesaj": f"'{kitap['ad']}' {uye} adına ödünç verildi."}


def iade_et(istek, veri):
    isbn = str(istek.get("isbn", "")).strip()
    uye = str(istek.get("uye", "")).strip()

    if uye == "":
        return hata("Üye adı boş olamaz.")
    kitap = kitap_bul(veri, isbn)
    if kitap is None:
        return hata("Kitap bulunamadı.")

    for kayit in veri["oduncler"]:
        if kayit["isbn"] == isbn and kayit["uye"] == uye:
            veri["oduncler"].remove(kayit)
            kitap["mevcut"] += 1
            kaydet(veri)
            return {"basarili": True, "mesaj": f"'{kitap['ad']}' iade alındı."}
    return hata("Bu üye adına bu kitap için ödünç kaydı yok.")


ISLEMLER = {
    "listele": listele,
    "ara": ara,
    "ekle": ekle,
    "odunc_al": odunc_al,
    "iade_et": iade_et,
}


# ---------- Ana döngü ----------
def main():
    veri = yukle()

    context = zmq.Context()
    socket = context.socket(zmq.REP)
    socket.bind(f"tcp://*:{PORT}")
    print(f"Sunucu {PORT} portunda dinliyor... (durdurmak için Ctrl+C)")

    while True:
        try:
            istek = socket.recv_json()
        except Exception:
            socket.send_json(hata("Geçersiz JSON."))
            continue

        print("Gelen:", istek)

        if not isinstance(istek, dict):
            cevap = hata("İstek bir JSON nesnesi olmalı.")
        else:
            fonksiyon = ISLEMLER.get(istek.get("islem"))
            if fonksiyon is None:
                cevap = hata("Bilinmeyen işlem.")
            else:
                try:
                    cevap = fonksiyon(istek, veri)
                except Exception as e:
                    cevap = hata(f"Sunucu hatası: {e}")

        socket.send_json(cevap)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nSunucu kapatıldı.")
