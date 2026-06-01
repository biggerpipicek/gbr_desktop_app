from PyQt6.QtWidgets import QMainWindow, QWidget, QHBoxLayout, QVBoxLayout, QStackedWidget, QMessageBox
from widgets.sidebar import Sidebar
from widgets.topbar import TopBar
from ui.login_page import LoginPage
from ui.dashboard_page import DashboardPage
from ui.inventory_page import InventoryPage
from ui.orders_page import OrdersPage          # New Page import
from ui.reports_page import ReportsPage
from ui.profile_page import ProfilePage        # Renamed file import

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("GBR Desktop")
        self.resize(1400, 900)

        # Load the user's persistent theme preference at startup
        from core.settings import AppSettings
        self.current_theme = AppSettings.get_theme()
        self.apply_theme(self.current_theme)

        self.root_stack = QStackedWidget()
        self.setCentralWidget(self.root_stack)

        self.login_page = LoginPage()
        self.root_stack.addWidget(self.login_page)

        # Main App Layout Container
        app_shell = QWidget()
        shell_layout = QHBoxLayout(app_shell)
        shell_layout.setContentsMargins(0, 0, 0, 0)

        self.sidebar = Sidebar()
        shell_layout.addWidget(self.sidebar)

        right_content_area = QWidget()
        right_layout = QVBoxLayout(right_content_area)
        
        self.topbar = TopBar()
        right_layout.addWidget(self.topbar)

        self.pages = QStackedWidget()
        right_layout.addWidget(self.pages)
        shell_layout.addWidget(right_content_area)
        self.root_stack.addWidget(app_shell)

        # Pages Instantiation
        self.dashboard_page = DashboardPage()
        self.inventory_page = InventoryPage()
        self.orders_page = OrdersPage()
        self.reports_page = ReportsPage()
        self.profile_page = ProfilePage()

        self.pages.addWidget(self.dashboard_page)
        self.pages.addWidget(self.inventory_page)
        self.pages.addWidget(self.orders_page)
        self.pages.addWidget(self.reports_page)
        self.pages.addWidget(self.profile_page)

        # Routing Signals
        self.login_page.login_successful.connect(self.unlock_application)

        self.sidebar.dashboard_btn.clicked.connect(lambda: self.pages.setCurrentWidget(self.dashboard_page))
        self.sidebar.inventory_btn.clicked.connect(lambda: self.pages.setCurrentWidget(self.inventory_page))
        self.sidebar.orders_btn.clicked.connect(lambda: self.pages.setCurrentWidget(self.orders_page))
        self.sidebar.reports_btn.clicked.connect(lambda: self.pages.setCurrentWidget(self.reports_page))
        self.sidebar.profile_btn.clicked.connect(lambda: self.pages.setCurrentWidget(self.profile_page))
        self.topbar.profile_clicked.connect(lambda: self.pages.setCurrentWidget(self.profile_page))

        self.profile_page.theme_changed.connect(self.apply_theme)

        self.root_stack.setCurrentIndex(0)
    
    def apply_theme(self, theme_name):
        """Reads the QSS stylesheet file and updates the global application style."""
        import os
        from PyQt6.QtWidgets import QApplication

        if theme_name == "Dark Mode":
            file_path = "styles/dark.qss"
        else:
            file_path = "styles/light.qss"

        if not os.path.exists(file_path):
            print(f"ERROR: Theme file not found at: {os.path.abspath(file_path)}")
            return

        try:
            with open(file_path, "r") as f:
                stylesheet_content = f.read()
                
                # Apply style across the app engine instance
                app = QApplication.instance()
                app.setStyleSheet(stylesheet_content)
                
                # Force every widget on the window to repaint and update structural caches
                self.style().unpolish(self)
                self.style().polish(self)
                self.update()
                
                print(f"Theme successfully changed to: {theme_name}")
        except Exception as e:
            print(f"Failed to read stylesheet {file_path}: {e}")

    def unlock_application(self):
        username = self.login_page.username_input.text()
        
        # 1. Apply the theme FIRST so the popup knows what color scheme to use
        self.apply_theme(self.current_theme)
        
        # 2. Show the message box (Passing 'self' as the parent forces it to inherit the style sheet)
        QMessageBox.information(self, "Success", f"Welcome back, {username}!")
        
        # 3. Load data and switch views
        self.profile_page.load_user_profile(username)
        self.inventory_page.load_inventory_data()
        self.orders_page.load_order_data()
        
        self.root_stack.setCurrentIndex(1)