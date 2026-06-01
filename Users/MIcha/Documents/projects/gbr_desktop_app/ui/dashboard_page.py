from PyQt6.QtWidgets import QWidget, QVBoxLayout, QLabel


class DashboardPage(QWidget):
    def __init__(self):
        super().__init__()

        layout = QVBoxLayout()
        self.setLayout(layout)

        title = QLabel("Dashboard")
        title.setStyleSheet("font-size: 28px; font-weight: bold;")

        layout.addWidget(title)