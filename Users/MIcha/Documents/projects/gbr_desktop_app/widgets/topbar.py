from PyQt6.QtWidgets import QWidget, QHBoxLayout, QLineEdit, QLabel, QPushButton
from PyQt6.QtCore import pyqtSignal

class TopBar(QWidget):
    # Create a custom signal that other windows can listen to
    profile_clicked = pyqtSignal()

    def __init__(self):
        super().__init__()
        layout = QHBoxLayout()
        self.setLayout(layout)

        self.search_input = QLineEdit()
        self.search_input.setPlaceholderText("Search...")
        layout.addWidget(self.search_input)

        layout.addStretch()

        self.user_label = QLabel("Admin")
        layout.addWidget(self.user_label)

        # This is your settings gear button
        self.settings_btn = QPushButton("⚙") 
        self.settings_btn.setFixedWidth(40)
        
        # Connect the internal click to our custom signal
        self.settings_btn.clicked.connect(self.profile_clicked.emit)
        layout.addWidget(self.settings_btn)