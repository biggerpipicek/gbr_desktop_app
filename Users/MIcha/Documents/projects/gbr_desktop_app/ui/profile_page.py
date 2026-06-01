# ui/profile_page.py
from PyQt6.QtWidgets import QWidget, QVBoxLayout, QHBoxLayout, QLabel, QGroupBox, QFormLayout, QLineEdit, QComboBox
from PyQt6.QtCore import pyqtSignal

class ProfilePage(QWidget):
    # Signal to notify main window when the theme dropdown changes
    theme_changed = pyqtSignal(str)

    def __init__(self):
        super().__init__()

        # Main layout for the page
        main_layout = QVBoxLayout()
        self.setLayout(main_layout)

        # Title Section
        title = QLabel("User Profile")
        title.setStyleSheet("font-size: 28px; font-weight: bold; margin-bottom: 15px;")
        main_layout.addWidget(title)

        # --- CENTERING ENGINE ---
        center_hbox = QHBoxLayout()
        
        # Left elastic spacer pushes content to the middle
        center_hbox.addStretch(1)
        
        # Dedicated form container with a locked width to prevent infinite stretching
        form_container = QWidget()
        form_container.setFixedWidth(550) 
        form_vbox = QVBoxLayout(form_container)
        form_vbox.setContentsMargins(0, 0, 0, 0)

        # --- SECTION 1: ACCOUNT DETAILS ---
        profile_group = QGroupBox("Account Details")
        form_layout = QFormLayout()
        
        self.id_field = QLineEdit()
        self.id_field.setReadOnly(True)
        form_layout.addRow(QLabel("User ID:"), self.id_field)

        self.username_field = QLineEdit()
        self.username_field.setReadOnly(True)
        form_layout.addRow(QLabel("Username:"), self.username_field)

        self.status_field = QLineEdit("Active")
        self.status_field.setReadOnly(True)
        form_layout.addRow(QLabel("Account Status:"), self.status_field)

        profile_group.setLayout(form_layout)
        form_vbox.addWidget(profile_group)

        # --- SECTION 2: APP PREFERENCES ---
        pref_group = QGroupBox("Application Preferences")
        pref_layout = QFormLayout()

        self.theme_dropdown = QComboBox()
        self.theme_dropdown.addItems(["Dark Mode", "Light Mode"])
        
        # Load the user's saved preference to set the initial index automatically
        from core.settings import AppSettings
        saved_theme = AppSettings.get_theme()
        self.theme_dropdown.setCurrentText(saved_theme)
        
        # Connect change signal directly to our internal handler
        self.theme_dropdown.currentTextChanged.connect(self.handle_theme_change)
        
        pref_layout.addRow(QLabel("Interface Theme:"), self.theme_dropdown)
        pref_group.setLayout(pref_layout)
        form_vbox.addWidget(pref_group)

        # Append our constrained container to the horizontal row
        center_hbox.addWidget(form_container)
        
        # Right elastic spacer completes the centering alignment
        center_hbox.addStretch(1)

        # Add the completed row assembly to our main stack layout
        main_layout.addLayout(center_hbox)
        
        # Bottom vertical spacer pushes everything to the top cleanly
        main_layout.addStretch(1)

    def load_user_profile(self, username):
        """Fetches active logged-in user credentials from the database layer."""
        from core.database import Database
        db = Database()
        user_data = db.get_user_profile(username)
        
        if user_data:
            self.id_field.setText(str(user_data.get('id', 'N/A')))
            self.username_field.setText(str(user_data.get('username', 'N/A')))

    def handle_theme_change(self, selected_theme):
        """Saves choice persistently to json disk and alerts the MainWindow framework."""
        from core.settings import AppSettings
        
        # Save choice to data/app_settings.json
        AppSettings.save_theme(selected_theme)
        
        # Emit signal to repaint app instantly
        self.theme_changed.emit(selected_theme)