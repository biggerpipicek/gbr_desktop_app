# core/database.py
import mysql.connector
import bcrypt

class Database:
    def __init__(self, host="127.0.0.1", user="root", password="", database="green_bridge_recycling_v2"):
        self.connection = mysql.connector.connect(
            host=host,
            user=user,
            password=password,
            database=database
        )
        self.cursor = self.connection.cursor(dictionary=True)

    def verify_user(self, username, plain_password):
        query = "SELECT password FROM users WHERE username = %s"
        self.cursor.execute(query, (username,))
        result = self.cursor.fetchone()
        if result:
            stored_hash = result['password']
            if isinstance(stored_hash, str):
                stored_hash = stored_hash.encode('utf-8')
            return bcrypt.checkpw(plain_password.encode('utf-8'), stored_hash)
        return False

    def get_user_profile(self, username):
        """Fetches profile details using only existing columns from phpMyAdmin."""
        query = "SELECT id, username FROM users WHERE username = %s"
        self.cursor.execute(query, (username,))
        return self.cursor.fetchone()

    def get_all_inventory(self):
        """Fetches material listings using only existing columns from phpMyAdmin."""
        query = "SELECT id, item_code, name, created_at FROM materials"
        self.cursor.execute(query)
        return self.cursor.fetchall()

    def get_all_orders(self):
        """Old fallback function for custom customer transaction orders."""
        query = "SELECT id, order_number, customer_name, total_weight, status FROM orders"
        self.cursor.execute(query)
        return self.cursor.fetchall()
    
    def get_calculated_inventory(self):
        """Calculates active stock level balances per item code material."""
        query = """
            SELECT 
                m.id,
                m.item_code,
                m.name AS material_name,
                COALESCE(SUM(CASE WHEN im.direction = 'in' THEN im.quantity ELSE -im.quantity END), 0) AS calculated_weight,
                m.created_at
            FROM materials m
            LEFT JOIN inventory_movements im ON m.id = im.material_id
            GROUP BY m.id, m.item_code, m.name, m.created_at;
        """
        # FIX: Changed self.conn to self.connection
        cursor = self.connection.cursor(dictionary=True)
        try:
            cursor.execute(query)
            return cursor.fetchall()
        except Exception as e:
            print(f"Error computing stock layout: {e}")
            return []
        finally:
            cursor.close()

    def get_orders_list(self):
        """Retrieves standard tracking list of order details grouped with customer names and currency metrics."""
        query = """
            SELECT 
                o.order_no,
                p.name AS client_name,
                o.price,
                o.currency,
                o.brutto_w AS cargo_weight,
                o.order_status AS status
            FROM orders o
            LEFT JOIN partners p ON o.partner_id = p.id;
        """
        cursor = self.connection.cursor(dictionary=True)
        try:
            cursor.execute(query)
            return cursor.fetchall()
        except Exception as e:
            print(f"Error fetching structural order metrics: {e}")
            return []
        finally:
            cursor.close()