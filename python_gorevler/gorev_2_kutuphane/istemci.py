"""
GÖREV 2 - İSTEMCİ (PyQt5 arayüzü + ZeroMQ REQ)
Tüm işlemler JSON olarak sunucuya gönderilir. Önce sunucu.py çalışmalı.
Çalıştırma: python istemci.py
"""
import sys
import zmq
from PyQt5.QtWidgets import (QApplication, QWidget, QLabel, QLineEdit, QPushButton,
                             QSpinBox, QTableWidget, QTableWidgetItem, QMessageBox,
                             QVBoxLayout, QHBoxLayout)

ADRES = "tcp://localhost:5555"


def satir(*parcalar):
    """Verilen widget'ları yan yana dizen bir satır döndürür."""
    kutu = QHBoxLayout()
    for parca in parcalar:
        kutu.addWidget(parca)
    return kutu


class Pencere(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Kütüphane Yönetim Sistemi")
        self.resize(760, 520)
        self.context = zmq.Context()

        # --- Arama satırı ---
        self.arama = QLineEdit()
        self.arama.setPlaceholderText("Kitap adı veya yazar ara...")
        ara_butonu = QPushButton("Ara")
        hepsi_butonu = QPushButton("Tümünü Göster")

        # --- Kitap tablosu ---
        self.tablo = QTableWidget()
        self.tablo.setColumnCount(5)
        self.tablo.setHorizontalHeaderLabels(["Ad", "Yazar", "ISBN", "Toplam", "Mevcut"])
        self.tablo.setEditTriggers(QTableWidget.NoEditTriggers)
        self.tablo.setSelectionBehavior(QTableWidget.SelectRows)
        self.tablo.horizontalHeader().setStretchLastSection(True)

        # --- Ödünç / iade satırı ---
        self.uye = QLineEdit()
        self.uye.setPlaceholderText("Üye adı")
        odunc_butonu = QPushButton("Ödünç Al")
        iade_butonu = QPushButton("İade Et")

        # --- Kitap ekleme satırı ---
        self.ad = QLineEdit()
        self.ad.setPlaceholderText("Kitap adı")
        self.yazar = QLineEdit()
        self.yazar.setPlaceholderText("Yazar")
        self.isbn = QLineEdit()
        self.isbn.setPlaceholderText("ISBN")
        self.adet = QSpinBox()
        self.adet.setRange(1, 1000)
        ekle_butonu = QPushButton("Kitap Ekle")

        # --- Hepsini alt alta diz ---
        ana = QVBoxLayout()
        ana.addWidget(QLabel("Kitap ara / listele"))
        ana.addLayout(satir(self.arama, ara_butonu, hepsi_butonu))
        ana.addWidget(self.tablo)
        ana.addWidget(QLabel("Ödünç / iade (önce tablodan kitap seç)"))
        ana.addLayout(satir(self.uye, odunc_butonu, iade_butonu))
        ana.addWidget(QLabel("Yeni kitap ekle (sağdaki kutu: adet)"))
        ana.addLayout(satir(self.ad, self.yazar, self.isbn, self.adet, ekle_butonu))
        self.setLayout(ana)

        # --- Butonları metotlara bağla (parantezsiz!) ---
        ara_butonu.clicked.connect(self.ara)
        self.arama.returnPressed.connect(self.ara)
        hepsi_butonu.clicked.connect(self.listele)
        odunc_butonu.clicked.connect(self.odunc_al)
        iade_butonu.clicked.connect(self.iade_et)
        ekle_butonu.clicked.connect(self.ekle)

        self.listele()

    # ------------------------------------------------ ZeroMQ
    def istek_gonder(self, istek):
        """Her istekte yeni REQ soketi açar. 3 sn cevap gelmezse vazgeçer."""
        soket = self.context.socket(zmq.REQ)
        soket.setsockopt(zmq.RCVTIMEO, 3000)
        soket.setsockopt(zmq.LINGER, 0)
        soket.connect(ADRES)
        try:
            soket.send_json(istek)
            return soket.recv_json()
        except zmq.Again:
            return {"basarili": False,
                    "hata": "Sunucudan cevap gelmedi. Sunucu çalışıyor mu?"}
        finally:
            soket.close()

    def gonder(self, istek):
        """İsteği yollar. Hata varsa uyarı kutusu açar ve None döndürür."""
        cevap = self.istek_gonder(istek)
        if not cevap["basarili"]:
            QMessageBox.warning(self, "Hata", cevap["hata"])
            return None
        return cevap

    # ------------------------------------------------ Tablo
    def tabloyu_doldur(self, kitaplar):
        self.tablo.setRowCount(len(kitaplar))
        for s, kitap in enumerate(kitaplar):
            for sutun, alan in enumerate(["ad", "yazar", "isbn", "adet", "mevcut"]):
                self.tablo.setItem(s, sutun, QTableWidgetItem(str(kitap[alan])))

    # ------------------------------------------------ Butonların işlemleri
    def listele(self):
        self.arama.clear()
        cevap = self.gonder({"islem": "listele"})
        if cevap:
            self.tabloyu_doldur(cevap["kitaplar"])

    def ara(self):
        cevap = self.gonder({"islem": "ara", "kelime": self.arama.text()})
        if cevap:
            self.tabloyu_doldur(cevap["kitaplar"])

    def ekle(self):
        cevap = self.gonder({"islem": "ekle", "ad": self.ad.text(),
                             "yazar": self.yazar.text(), "isbn": self.isbn.text(),
                             "adet": self.adet.value()})
        if cevap:
            QMessageBox.information(self, "Başarılı", cevap["mesaj"])
            for kutu in (self.ad, self.yazar, self.isbn):
                kutu.clear()
            self.adet.setValue(1)
            self.listele()

    def odunc_al(self):
        self.odunc_iade("odunc_al")

    def iade_et(self):
        self.odunc_iade("iade_et")

    def odunc_iade(self, islem):
        secili = self.tablo.currentRow()
        if secili < 0:
            QMessageBox.warning(self, "Hata", "Önce tablodan bir kitap seç.")
            return
        isbn = self.tablo.item(secili, 2).text()
        cevap = self.gonder({"islem": islem, "isbn": isbn, "uye": self.uye.text()})
        if cevap:
            QMessageBox.information(self, "Başarılı", cevap["mesaj"])
            self.ara()                      # tabloyu güncel stokla yenile


if __name__ == "__main__":
    app = QApplication(sys.argv)
    pencere = Pencere()
    pencere.show()
    sys.exit(app.exec_())
