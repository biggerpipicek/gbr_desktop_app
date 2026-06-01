from PyQt6.QtWidgets import QWidget, QVBoxLayout, QLabel, QLineEdit, QPushButton, QMessageBox
from PyQt6.QtCore import pyqtSignal, Qt
from core.database import Database

class LoginPage(QWidget):
    login_successful = pyqtSignal()

    def __init__(self):
        super().__init__()
        self.db = Database()

        # Main Layout centered
        layout = QVBoxLayout()
        layout.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.setLayout(layout)

        # Container styling box
        container = QWidget()
        container.setFixedWidth(350)
        container_layout = QVBoxLayout(container)

        title = QLabel("Welcome back!")
        title.setStyleSheet("font-size: 24px; font-weight: bold; margin-bottom: 20px;")
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        container_layout.addWidget(title)

        self.username_input = QLineEdit()
        self.username_input.setPlaceholderText("Username...")
        self.username_input.setStyleSheet("padding: 8px; font-size: 14px;")
        container_layout.addWidget(self.username_input)    

        self.password_input = QLineEdit()
        self.password_input.setPlaceholderText("Password...")
        self.password_input.setEchoMode(QLineEdit.EchoMode.Password)
        self.password_input.setStyleSheet("padding: 8px; font-size: 14px; margin-top: 10px;")
        container_layout.addWidget(self.password_input)

        self.login_btn = QPushButton("Login")
        self.login_btn.setStyleSheet("padding: 10px; font-size: 14px; font-weight: bold; margin-top: 15px;")
        self.login_btn.clicked.connect(self.handle_login)
        container_layout.addWidget(self.login_btn)

        layout.addWidget(container)

    def handle_login(self):
        username = self.username_input.text()
        password = self.password_input.text() # Fixed extraction here

        if self.db.verify_user(username, password):
            self.login_successful.emit()
        else:
            QMessageBox.warning(self, "Login Failed!", "Invalid username or password.")