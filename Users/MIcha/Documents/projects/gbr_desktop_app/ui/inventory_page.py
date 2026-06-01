# ui/inventory_page.py
from PyQt6.QtWidgets import QWidget, QVBoxLayout, QLabel, QTableWidget, QTableWidgetItem, QHeaderView
from core.database import Database

class InventoryPage(QWidget):
    def __init__(self):
        super().__init__()
        # Initialize database link
        self.db = Database()
        
        # Layout management
        layout = QVBoxLayout()
        self.setLayout(layout)
        
        # Main Title Header Component
        title = QLabel("Inventory Dashboard")
        title.setStyleSheet("font-size: 28px; font-weight: bold; margin-bottom: 15px;")
        layout.addWidget(title)
        
        # --- CONSTRUCT INVENTORY DATA GRID ---
        self.table = QTableWidget()
        self.table.setColumnCount(5) 
        self.table.setHorizontalHeaderLabels(["ID", "Item Code", "Material Name", "Weight (kg)", "Created At"])
        
        # Set up correct PyQt6 Header Resize Casing
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
        
        # Make the table cleanly read-only
        self.table.setEditTriggers(QTableWidget.EditTrigger.NoEditTriggers)
        
        layout.addWidget(self.table)

    def load_inventory_data(self):
        """Fetches calculated real stock quantities from MySQL and loads the table grid."""
        # 1. Clear out any old rows currently showing in the table view
        self.table.setRowCount(0)
        
        # 2. Get calculated stock items from your backend database method
        inventory_items = self.db.get_calculated_inventory()
        
        # 3. Loop through your MySQL rows and map them into the grid
        for row_idx, item in enumerate(inventory_items):
            self.table.insertRow(row_idx)
            
            # Extract fields safely using .get() to prevent NoneType crashes
            item_id = str(item.get('id', 'N/A'))
            item_code = str(item.get('item_code', 'N/A'))
            material_name = str(item.get('material_name', 'N/A'))
            created_at = str(item.get('created_at', 'N/A'))
            
            # Format the live calculated weight metric nicely to 1 decimal place
            weight_val = item.get('calculated_weight', 0.0)
            weight_str = f"{weight_val:.1f} kg"
            
            # Inject data into explicit column positions
            self.table.setItem(row_idx, 0, QTableWidgetItem(item_id))
            self.table.setItem(row_idx, 1, QTableWidgetItem(item_code))
            self.table.setItem(row_idx, 2, QTableWidgetItem(material_name))
            self.table.setItem(row_idx, 3, QTableWidgetItem(weight_str))
            self.table.setItem(row_idx, 4, QTableWidgetItem(created_at))