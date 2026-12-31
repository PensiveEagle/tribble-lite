from PyQt6.QtWidgets import QApplication, QWidget, QGridLayout, QLabel, QLineEdit, QComboBox, QPushButton
import sys

class SpeedCalculator(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Age Calculator")
        grid = QGridLayout()
        
        # Create Widgets
        distance_label = QLabel("Distance: ")
        self.distance_line_edit = QLineEdit()
        self.distance_units = QComboBox()
        self.distance_units.addItems(["Metric (km)", "Imperial (miles)"])
        
        time_label = QLabel("Time (s): ")
        self.time_line_edit = QLineEdit()
        
        calculate_button = QPushButton("Calculate")
        calculate_button.clicked.connect(self.calculate_speed)
        
        self.output_label = QLabel("")
        
        # Add Widgets to Grid
        grid.addWidget(distance_label, 0, 0)
        grid.addWidget(self.distance_line_edit, 0, 1)
        grid.addWidget(self.distance_units, 0, 2)
        
        grid.addWidget(time_label, 1, 0)
        grid.addWidget(self.time_line_edit, 1, 1)
        
        grid.addWidget(calculate_button, 2, 1)
        
        grid.addWidget(self.output_label, 4, 0, 1, 3)
        
        
        self.setLayout(grid)
        
        
    def calculate_speed(self):
        speed = int(self.distance_line_edit.text()) / int(self.time_line_edit.text())
        if self.distance_units.currentText() == "Metric (km)":
            units = "km"
        else:
            units = "miles"
        self.output_label.setText(f"Average speed: {speed} {units}/h")
        
        
app = QApplication(sys.argv)
speed_calculator = SpeedCalculator()
speed_calculator.show()
sys.exit(app.exec())