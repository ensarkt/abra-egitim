#PyQt5'in temel iskeleti

import sys
from PyQt5.QtWidgets import QApplication, QWidget

app = QApplication(sys.argv)
pencere = QWidget()
pencere.setWindowTitle("Kütüphane")
pencere.resize(400, 300)
pencere.show()
sys.exit(app.exec_())
