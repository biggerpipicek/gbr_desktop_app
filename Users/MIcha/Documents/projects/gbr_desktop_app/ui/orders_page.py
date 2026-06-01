# ui/orders_page.py
from PyQt6.QtWidgets import QWidget, QVBoxLayout, QLabel, QTableWidget, QTableWidgetItem, QHeaderView
from core.database import Database

class OrdersPage(QWidget):
    def __init__(self):
        super().__init__()
        self.db = Database()

        main_layout = QVBoxLayout()
        self.setLayout(main_layout)

        title = QLabel("Order Shipments Tracker")
        title.setStyleSheet("font-size: 28px; font-weight: bold; margin-bottom: 15px;")
        main_layout.addWidget(title)

        # --- CONSTRUCT ORDERS DATA GRID ---
        self.orders_table = QTableWidget()
        self.orders_table.setColumnCount(5) # Changed from 4 to 5
        self.orders_table.setHorizontalHeaderLabels(["Order #", "Client Name", "Cargo Weight", "Total Price", "Status"])
        
        self.orders_table.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
        self.orders_table.setEditTriggers(QTableWidget.EditTrigger.NoEditTriggers)
        
        main_layout.addWidget(self.orders_table)

    def load_order_data(self):
        """Fetches joined order tracking list entries and updates UI dashboard grid."""
        self.orders_table.setRowCount(0)
        orders_list = self.db.get_orders_list()
        
        # Dictionary map to match ISO codes to local currency layouts
        currency_map = {
            'EUR': '€',
            'USD': '$',
            'GBP': '£',
            'CZK': ' Kč',  # Typically placed after the number
            'PLN': ' zł',  # Typically placed after the number
            'JPY': '¥'
        }
        
        for row_idx, order in enumerate(orders_list):
            self.orders_table.insertRow(row_idx)
            
            order_no = str(order.get('order_no', 'N/A'))
            client_name = str(order.get('client_name') or 'Unknown Client')
            
            # Format weight
            weight_val = order.get('cargo_weight')
            weight_str = f"{weight_val:.2f} kg" if weight_val is not None else "0.00 kg"
            
            # --- ADVANCED CURRENCY DISPLAY ENGINE ---
            price_val = order.get('price')  # Matched to your o.price query field
            raw_currency = str(order.get('currency') or 'EUR').strip().upper()
            
            if price_val is not None:
                formatted_num = f"{price_val:,.2f}"
                
                # Check how to display the currency sign cleanly
                if raw_currency in currency_map:
                    symbol = currency_map[raw_currency]
                    # If it's CZK or PLN, append it to the back; otherwise, prepend to front
                    if raw_currency in ['CZK', 'PLN']:
                        price_str = f"{formatted_num}{symbol}"
                    else:
                        price_str = f"{symbol}{formatted_num}"
                else:
                    # Fallback default style if a new currency shows up in database
                    price_str = f"{formatted_num} {raw_currency}"
            else:
                # Handle null values elegantly
                price_str = "€0.00" if raw_currency == 'EUR' else f"0.00 {raw_currency}"
            
            status_str = str(order.get('status', 'Pending')).capitalize()
            
            # Inject items explicitly into targeted column positions
            self.orders_table.setItem(row_idx, 0, QTableWidgetItem(order_no))
            self.orders_table.setItem(row_idx, 1, QTableWidgetItem(client_name))
            self.orders_table.setItem(row_idx, 2, QTableWidgetItem(weight_str))
            self.orders_table.setItem(row_idx, 3, QTableWidgetItem(price_str)) 
            self.orders_table.setItem(row_idx, 4, QTableWidgetItem(status_str))