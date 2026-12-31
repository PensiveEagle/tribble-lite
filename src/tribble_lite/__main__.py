from tribble_lite.windows import MainWindow
from PyQt6.QtWidgets import QApplication
import sys

app = QApplication(sys.argv)
tribble_lite = MainWindow.Display()
tribble_lite.show()
sys.exit(app.exec())