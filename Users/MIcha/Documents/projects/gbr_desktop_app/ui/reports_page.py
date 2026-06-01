from PyQt6.QtWidgets import QWidget, QVBoxLayout, QLabel


class ReportsPage(QWidget):
    def __init__(self):
        super().__init__()

        layout = QVBoxLayout()
        self.setLayout(layout)

        title = QLabel("Reports")
        title.setStyleSheet("font-size: 28px; font-weight: bold;")

        layout.addWidget(title)