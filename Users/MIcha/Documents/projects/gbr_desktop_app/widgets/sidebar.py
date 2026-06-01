from PyQt6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QPushButton
)


class Sidebar(QWidget):
    def __init__(self):
        super().__init__()

        self.setFixedWidth(220)

        layout = QVBoxLayout()
        self.setLayout(layout)

        self.dashboard_btn = QPushButton("Dashboard")
        self.inventory_btn = QPushButton("Inventory")
        self.orders_btn = QPushButton("Orders")
        self.reports_btn = QPushButton("Reports")
        self.profile_btn = QPushButton("Profile")

        layout.addWidget(self.dashboard_btn)
        layout.addWidget(self.inventory_btn)
        layout.addWidget(self.orders_btn)
        layout.addWidget(self.reports_btn)
        layout.addWidget(self.profile_btn)

        layout.addStretch()