"""
GÖREV 2 - SUNUCU (ZeroMQ REP)
Kitap ve ödünç bilgileri ornek.json dosyasında tutulur.
Çalıştırma: python sunucu.py
"""
import json
import os
import zmq

DOSYA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "ornek.json")
PORT = 5555

# ornek.json yoksa bu veriyle oluşturulur
ORNEK_VERI = {
    "kitaplar": [
        {"ad": "Suç ve Ceza", "yazar": "Dostoyevski", "isbn": "111", "adet": 3, "mevcut": 3},
        {"ad": "Sefiller", "yazar": "Victor Hugo", "isbn": "222", "adet": 2, "mevcut": 2},
        {"ad": "Simyacı", "yazar": "Paulo Coelho", "isbn": "333", "adet": 1, "mevcut": 1},
    ],
    "oduncler": [],
}


# ---------- Dosya ----------
def kaydet(veri):
    with open(DOSYA, "w", encoding="utf-8") as f:
        json.dump(veri, f, ensure_ascii=False, indent=2)


def yukle():
    if not os.path.exists(DOSYA):
        kaydet(ORNEK_VERI)
    with open(DOSYA, "r", encoding="utf-8") as f:
        return json.load(f)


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
    kelime = istek["kelime"].strip().lower()      # boş kelime her şeyle eşleşir
    bulunanlar = [k for k in veri["kitaplar"]
                  if kelime in k["ad"].lower() or kelime in k["yazar"].lower()]
    return {"basarili": True, "kitaplar": bulunanlar}


def ekle(istek, veri):
    ad = istek["ad"].strip()
    yazar = istek["yazar"].strip()
    isbn = istek["isbn"].strip()
    adet = istek["adet"]

    if not ad or not yazar or not isbn:
        return hata("Kitap adı, yazar ve ISBN boş olamaz.")
    if not isinstance(adet, int) or adet < 1:
        return hata("Adet 1 veya daha büyük bir sayı olmalı.")
    if kitap_bul(veri, isbn):
        return hata("Bu ISBN ile kayıtlı bir kitap zaten var.")

    veri["kitaplar"].append({"ad": ad, "yazar": yazar, "isbn": isbn,
                             "adet": adet, "mevcut": adet})
    kaydet(veri)
    return {"basarili": True, "mesaj": f"'{ad}' eklendi."}


def odunc_al(istek, veri):
    isbn = istek["isbn"]
    uye = istek["uye"].strip()
    kitap = kitap_bul(veri, isbn)

    if not uye:
        return hata("Üye adı boş olamaz.")
    if kitap is None:
        return hata("Kitap bulunamadı.")
    if kitap["mevcut"] < 1:
        return hata("Bu kitabın tüm kopyaları ödünçte.")

    kitap["mevcut"] -= 1
    veri["oduncler"].append({"isbn": isbn, "uye": uye})
    kaydet(veri)
    return {"basarili": True, "mesaj": f"'{kitap['ad']}' {uye} adına ödünç verildi."}


def iade_et(istek, veri):
    isbn = istek["isbn"]
    kayit = {"isbn": isbn, "uye": istek["uye"].strip()}

    if kayit not in veri["oduncler"]:
        return hata("Bu üye adına bu kitap için ödünç kaydı yok.")

    veri["oduncler"].remove(kayit)
    kitap = kitap_bul(veri, isbn)
    kitap["mevcut"] += 1
    kaydet(veri)
    return {"basarili": True, "mesaj": f"'{kitap['ad']}' iade alındı."}


# gelen "islem" adına göre çalışacak fonksiyon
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
    try:
        socket.bind(f"tcp://*:{PORT}")
    except zmq.ZMQError:
        print(f"Hata: {PORT} portu dolu. Sunucu zaten açık olabilir.")
        return
    print(f"Sunucu {PORT} portunda dinliyor... (durdurmak için Ctrl+C)")

    while True:
        try:
            istek = socket.recv_json()
            print("Gelen:", istek)
            cevap = ISLEMLER[istek["islem"]](istek, veri)
        except Exception as e:                  # bozuk/eksik istek sunucuyu çökertmesin
            cevap = hata(f"Geçersiz istek: {e!r}")
        socket.send_json(cevap)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nSunucu kapatıldı.")
