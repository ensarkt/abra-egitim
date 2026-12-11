#Widget'lar
import sys
from PyQt5.QtWidgets import (QApplication, QWidget, QVBoxLayout, QLabel, QLineEdit, QPushButton , QSpinBox)

class Pencere(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Widget'lar")
        self.etiket = QLabel("İsmini yaz:")
        self.kutu = QLineEdit()
        self.buton = QPushButton("Selamla")
        self.sonuc = QLabel("")
        self.resize(600, 300)

        yerlesim = QVBoxLayout()
        yerlesim.addWidget(self.etiket)
        yerlesim.addWidget(self.kutu)
        yerlesim.addWidget(self.buton)
        yerlesim.addWidget(self.sonuc)
        self.setLayout(yerlesim)
        self.buton.clicked.connect(self.selamla)

    def selamla(self):
        isim = self.kutu.text()
        self.sonuc.setText(f"Merhaba {isim}!")
        self.kutu.clear()

app = QApplication(sys.argv)
p = Pencere()
p.show()
sys.exit(app.exec_())
