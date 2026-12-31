from PyQt6.QtWidgets import QMainWindow, QMenu, QTableWidget
from PyQt6.QtGui import QAction

class Display(QMainWindow):
    def __init__(self):
        super().__init__()
        
        self.setWindowTitle("Tribble Lite")
        
        # -------- #
        # Menu Bar #
        # -------- #
        file_menu_item: QMenu = self.menuBar().addMenu("&File") # type: ignore
        add_student_action = QAction("Add student", self)
        file_menu_item.addAction(add_student_action)
        
        help_menu_item: QMenu = self.menuBar().addMenu("&Help") # type: ignore
        about_action = QAction("About", self)
        help_menu_item.addAction(about_action)
        
        # ----------------- #
        # Table of Students #
        # ----------------- #
        self.student_table = QTableWidget()
        self.student_table.setColumnCount(4)
        self.student_table.setHorizontalHeaderLabels(("Id", "Name", "Course", "Telephone"))
        self.setCentralWidget(self.student_table)
        
    
    
    
    
    def load_data(self):
        self.student_table
        
        
        