"""
Görev 2 - İSTEMCİ: PyQt5 arayüzü. Tüm işlemler ZeroMQ REQ soketi ile
JSON mesajı olarak sunucuya gönderilir. Önce sunucu.py çalışmalı.
Çalıştırma: python istemci.py
"""
import sys
import zmq
from PyQt5.QtWidgets import (
    QApplication, QWidget, QTabWidget, QLabel, QLineEdit, QPushButton,
    QSpinBox, QTableWidget, QTableWidgetItem, QMessageBox,
    QVBoxLayout, QHBoxLayout, QFormLayout,
)
from PyQt5.QtCore import Qt

ADRES = "tcp://localhost:5555"
BEKLEME_MS = 3000          # 3 sn cevap gelmezse vazgeç


class KutuphanePenceresi(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Kütüphane Yönetim Sistemi")
        self.resize(700, 480)

        self.context = zmq.Context()
        self.socket = None
        self.baglan()

        self.arayuzu_kur()
        self.kitaplari_yukle()

    # ------------------------------------------------ ZeroMQ
    def baglan(self):
        if self.socket is not None:
            self.socket.close(linger=0)
        self.socket = self.context.socket(zmq.REQ)
        self.socket.setsockopt(zmq.RCVTIMEO, BEKLEME_MS)
        self.socket.setsockopt(zmq.LINGER, 0)
        self.socket.connect(ADRES)

    def istek_gonder(self, istek):
        """İsteği sunucuya yollar, cevap sözlüğünü döndürür."""
        try:
            self.socket.send_json(istek)
            return self.socket.recv_json()
        except zmq.Again:
            self.baglan()   # REQ soketi takılı kalır, yenisini kur
            return {"basarili": False,
                    "hata": "Sunucudan cevap gelmedi. Sunucu çalışıyor mu?"}

    # ------------------------------------------------ Arayüz
    def arayuzu_kur(self):
        baslik = QLabel("📚 Kütüphane Yönetim Sistemi")
        baslik.setAlignment(Qt.AlignCenter)
        baslik.setStyleSheet("font-size: 20px; font-weight: bold;")

        self.sekmeler = QTabWidget()
        self.sekmeler.addTab(self.liste_sekmesi(), "Kitaplar")
        self.sekmeler.addTab(self.ekle_sekmesi(), "Kitap Ekle")

        self.durum = QLabel("")
        self.durum.setStyleSheet("color: gray;")

        ana = QVBoxLayout()
        ana.addWidget(baslik)
        ana.addWidget(self.sekmeler)
        ana.addWidget(self.durum)
        self.setLayout(ana)

    def liste_sekmesi(self):
        sekme = QWidget()

        self.arama_kutusu = QLineEdit()
        self.arama_kutusu.setPlaceholderText("Kitap adı veya yazar ara...")
        ara_butonu = QPushButton("Ara")
        hepsi_butonu = QPushButton("Tümünü Göster")
        arama_satiri = QHBoxLayout()
        arama_satiri.addWidget(self.arama_kutusu)
        arama_satiri.addWidget(ara_butonu)
        arama_satiri.addWidget(hepsi_butonu)

        self.tablo = QTableWidget()
        self.tablo.setColumnCount(5)
        self.tablo.setHorizontalHeaderLabels(["Ad", "Yazar", "ISBN", "Toplam", "Mevcut"])
        self.tablo.setEditTriggers(QTableWidget.NoEditTriggers)
        self.tablo.setSelectionBehavior(QTableWidget.SelectRows)
        self.tablo.horizontalHeader().setStretchLastSection(True)

        self.uye_kutusu = QLineEdit()
        self.uye_kutusu.setPlaceholderText("Üye adı")
        odunc_butonu = QPushButton("Ödünç Al")
        iade_butonu = QPushButton("İade Et")
        alt_satir = QHBoxLayout()
        alt_satir.addWidget(self.uye_kutusu)
        alt_satir.addWidget(odunc_butonu)
        alt_satir.addWidget(iade_butonu)

        yerlesim = QVBoxLayout()
        yerlesim.addLayout(arama_satiri)
        yerlesim.addWidget(self.tablo)
        yerlesim.addLayout(alt_satir)
        sekme.setLayout(yerlesim)

        ara_butonu.clicked.connect(self.ara)
        self.arama_kutusu.returnPressed.connect(self.ara)
        hepsi_butonu.clicked.connect(self.tumunu_goster)
        odunc_butonu.clicked.connect(self.odunc_al)
        iade_butonu.clicked.connect(self.iade_et)
        return sekme

    def ekle_sekmesi(self):
        sekme = QWidget()

        self.ad_kutusu = QLineEdit()
        self.yazar_kutusu = QLineEdit()
        self.isbn_kutusu = QLineEdit()
        self.adet_kutusu = QSpinBox()
        self.adet_kutusu.setMinimum(1)
        self.adet_kutusu.setMaximum(1000)

        form = QFormLayout()
        form.addRow("Kitap adı:", self.ad_kutusu)
        form.addRow("Yazar:", self.yazar_kutusu)
        form.addRow("ISBN:", self.isbn_kutusu)
        form.addRow("Adet:", self.adet_kutusu)

        ekle_butonu = QPushButton("Kitabı Ekle")
        ekle_butonu.clicked.connect(self.kitap_ekle)

        yerlesim = QVBoxLayout()
        yerlesim.addLayout(form)
        yerlesim.addWidget(ekle_butonu)
        yerlesim.addStretch()
        sekme.setLayout(yerlesim)
        return sekme

    # ------------------------------------------------ Yardımcılar
    def hata_goster(self, cevap):
        QMessageBox.warning(self, "Hata", cevap["hata"])

    def tabloyu_doldur(self, kitaplar):
        self.tablo.setRowCount(len(kitaplar))
        for satir, kitap in enumerate(kitaplar):
            self.tablo.setItem(satir, 0, QTableWidgetItem(kitap["ad"]))
            self.tablo.setItem(satir, 1, QTableWidgetItem(kitap["yazar"]))
            self.tablo.setItem(satir, 2, QTableWidgetItem(kitap["isbn"]))
            self.tablo.setItem(satir, 3, QTableWidgetItem(str(kitap["adet"])))
            self.tablo.setItem(satir, 4, QTableWidgetItem(str(kitap["mevcut"])))

    def secili_isbn(self):
        satir = self.tablo.currentRow()
        if satir < 0:
            QMessageBox.warning(self, "Hata", "Önce tablodan bir kitap seç.")
            return None
        return self.tablo.item(satir, 2).text()

    # ------------------------------------------------ Butonların işlemleri
    def kitaplari_yukle(self):
        cevap = self.istek_gonder({"islem": "listele"})
        if cevap["basarili"]:
            self.tabloyu_doldur(cevap["kitaplar"])
        else:
            self.hata_goster(cevap)

    def tumunu_goster(self):
        self.arama_kutusu.clear()
        self.kitaplari_yukle()
        self.durum.setText("")

    def ara(self):
        cevap = self.istek_gonder({"islem": "ara", "kelime": self.arama_kutusu.text()})
        if cevap["basarili"]:
            self.tabloyu_doldur(cevap["kitaplar"])
            self.durum.setText(f"{len(cevap['kitaplar'])} sonuç bulundu.")
        else:
            self.hata_goster(cevap)

    def kitap_ekle(self):
        cevap = self.istek_gonder({
            "islem": "ekle",
            "ad": self.ad_kutusu.text(),
            "yazar": self.yazar_kutusu.text(),
            "isbn": self.isbn_kutusu.text(),
            "adet": self.adet_kutusu.value(),
        })
        if cevap["basarili"]:
            QMessageBox.information(self, "Başarılı", cevap["mesaj"])
            self.ad_kutusu.clear()
            self.yazar_kutusu.clear()
            self.isbn_kutusu.clear()
            self.adet_kutusu.setValue(1)
            self.kitaplari_yukle()
            self.durum.setText(cevap["mesaj"])
            self.sekmeler.setCurrentIndex(0)
        else:
            self.hata_goster(cevap)

    def odunc_al(self):
        self.odunc_islemi("odunc_al")

    def iade_et(self):
        self.odunc_islemi("iade_et")

    def odunc_islemi(self, islem):
        isbn = self.secili_isbn()
        if isbn is None:
            return
        cevap = self.istek_gonder({"islem": islem, "isbn": isbn,
                                   "uye": self.uye_kutusu.text()})
        if cevap["basarili"]:
            self.kitaplari_yukle()
            self.durum.setText(cevap["mesaj"])
        else:
            self.hata_goster(cevap)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    pencere = KutuphanePenceresi()
    pencere.show()
    sys.exit(app.exec_())
