import mysql.connector
from mysql.connector import Error
import os
from dotenv import load_dotenv
import hashlib
from datetime import datetime

load_dotenv()

class Database:
    def __init__(self):
        self.connection = None
        self.connect()

    def connect(self):
        try:
            if self.connection and self.connection.is_connected():
                try:
                    self.connection.rollback()
                except:
                    pass
                self.connection.close()
            
            self.connection = mysql.connector.connect(
                host=os.getenv('DB_HOST'),
                user=os.getenv('DB_USER'),
                password=os.getenv('DB_PASSWORD'),
                database=os.getenv('DB_NAME'),
                port=int(os.getenv('DB_PORT', 3306)),
                autocommit=True  # Enable autocommit by default
            )
        except Error as e:
            print(f"Error connecting to MySQL Database: {e}")

    def ensure_connection(self):
        try:
            if not self.connection or not self.connection.is_connected():
                self.connect()
                return
            
            # Force a new connection to ensure clean state
            self.connect()
        except Error as e:
            print(f"Error ensuring connection: {e}")
            self.connect()

    def get_all_cars(self):
        try:
            cursor = self.connection.cursor(dictionary=True)
            query = """
                SELECT c.*, cb.brand_name, m.model_name, ct.type_name, 
                       ft.fuel_name, cs.status_name, c.image_url,
                       b.branch_name, b.location
                FROM car c
                JOIN car_brands cb ON c.car_brands_brand_id = cb.brand_id
                JOIN model m ON c.model_model_id = m.model_id
                JOIN car_types ct ON c.car_types_type_id = ct.type_id
                JOIN fuel_types ft ON c.fuel_types_fuel_id = ft.fuel_id
                JOIN car_status cs ON c.car_status_status_id = cs.status_id
                LEFT JOIN branch b ON c.branch_branch_id = b.branch_id
            """
            cursor.execute(query)
            return cursor.fetchall()
        except Error as e:
            print(f"Error fetching cars: {e}")
            return []
        finally:
            cursor.close()

    def get_available_cars(self):
        try:
            cursor = self.connection.cursor(dictionary=True)
            query = """
                SELECT c.*, cb.brand_name, m.model_name, ct.type_name, 
                       ft.fuel_name, cs.status_name, c.image_url,
                       b.branch_name, b.location
                FROM car c
                JOIN car_brands cb ON c.car_brands_brand_id = cb.brand_id
                JOIN model m ON c.model_model_id = m.model_id
                JOIN car_types ct ON c.car_types_type_id = ct.type_id
                JOIN fuel_types ft ON c.fuel_types_fuel_id = ft.fuel_id
                JOIN car_status cs ON c.car_status_status_id = cs.status_id
                LEFT JOIN branch b ON c.branch_branch_id = b.branch_id
                WHERE cs.status_name = 'Available'
            """
            cursor.execute(query)
            return cursor.fetchall()
        except Error as e:
            print(f"Error fetching available cars: {e}")
            return []
        finally:
            cursor.close()

    def filter_cars(self, filters):
        try:
            cursor = self.connection.cursor(dictionary=True)
            query = """
                SELECT DISTINCT c.*, cb.brand_name, m.model_name, ct.type_name, 
                       ft.fuel_name, cs.status_name, c.image_url,
                       b.branch_name, b.location
                FROM car c
                JOIN car_brands cb ON c.car_brands_brand_id = cb.brand_id
                JOIN model m ON c.model_model_id = m.model_id
                JOIN car_types ct ON c.car_types_type_id = ct.type_id
                JOIN fuel_types ft ON c.fuel_types_fuel_id = ft.fuel_id
                JOIN car_status cs ON c.car_status_status_id = cs.status_id
                LEFT JOIN branch b ON c.branch_branch_id = b.branch_id
                WHERE cs.status_name = 'Available'
            """
            params = []
            
            # Build WHERE clause only for selected filters
            if filters.get('brand'):
                query += " AND cb.brand_name = %s"
                params.append(filters['brand'])
            
            if filters.get('type'):
                query += " AND ct.type_name = %s"
                params.append(filters['type'])
            
            if filters.get('fuel'):
                query += " AND ft.fuel_name = %s"
                params.append(filters['fuel'])
            
            if filters.get('location'):
                query += " AND b.branch_name = %s"
                params.append(filters['location'])
            
            # Add range filters
            query += " AND c.year BETWEEN %s AND %s"
            params.extend([filters['min_year'], filters['max_year']])
            
            query += " AND c.daily_rate BETWEEN %s AND %s"
            params.extend([filters['min_price'], filters['max_price']])
            
            # Add ordering for consistency
            query += " ORDER BY c.daily_rate ASC"
            
            cursor.execute(query, params)
            return cursor.fetchall()
        except Error as e:
            print(f"Error filtering cars: {e}")
            return []
        finally:
            cursor.close()

    def search_cars(self, search_term):
        try:
            cursor = self.connection.cursor(dictionary=True)
            query = """
                SELECT DISTINCT c.*, cb.brand_name, m.model_name, ct.type_name, 
                       ft.fuel_name, cs.status_name, c.image_url,
                       b.branch_name, b.location
                FROM car c
                JOIN car_brands cb ON c.car_brands_brand_id = cb.brand_id
                JOIN model m ON c.model_model_id = m.model_id
                JOIN car_types ct ON c.car_types_type_id = ct.type_id
                JOIN fuel_types ft ON c.fuel_types_fuel_id = ft.fuel_id
                JOIN car_status cs ON c.car_status_status_id = cs.status_id
                LEFT JOIN branch b ON c.branch_branch_id = b.branch_id
                WHERE cs.status_name = 'Available'
                AND (
                    cb.brand_name LIKE %s 
                    OR m.model_name LIKE %s
                    OR ct.type_name LIKE %s
                    OR b.location LIKE %s
                )
                ORDER BY c.daily_rate ASC
            """
            search_pattern = f"%{search_term}%"
            params = [search_pattern] * 4
            cursor.execute(query, params)
            return cursor.fetchall()
        except Error as e:
            print(f"Error searching cars: {e}")
            return []
        finally:
            cursor.close()

    def get_filter_options(self):
        try:
            cursor = self.connection.cursor(dictionary=True)
            options = {}
            
            # Get all filter options in a single query
            query = """
                SELECT 
                    (SELECT GROUP_CONCAT(DISTINCT brand_name ORDER BY brand_name) FROM car_brands) as brands,
                    (SELECT GROUP_CONCAT(DISTINCT type_name ORDER BY type_name) FROM car_types) as types,
                    (SELECT GROUP_CONCAT(DISTINCT fuel_name ORDER BY fuel_name) FROM fuel_types) as fuels,
                    (SELECT GROUP_CONCAT(DISTINCT branch_name ORDER BY branch_name) FROM branch) as locations,
                    (SELECT MIN(year) FROM car) as min_year,
                    (SELECT MAX(year) FROM car) as max_year,
                    (SELECT MIN(daily_rate) FROM car) as min_price,
                    (SELECT MAX(daily_rate) FROM car) as max_price
            """
            cursor.execute(query)
            result = cursor.fetchone()
            
            # Process results
            options['brands'] = result['brands'].split(',') if result['brands'] else []
            options['types'] = result['types'].split(',') if result['types'] else []
            options['fuel_types'] = result['fuels'].split(',') if result['fuels'] else []
            options['locations'] = result['locations'].split(',') if result['locations'] else []
            
            options['year_range'] = {
                'min': int(result['min_year']) if result['min_year'] else 2020,
                'max': int(result['max_year']) if result['max_year'] else 2024
            }
            
            options['price_range'] = {
                'min': float(result['min_price']) if result['min_price'] else 0.0,
                'max': float(result['max_price']) if result['max_price'] else 1000.0
            }
            
            return options
        except Error as e:
            print(f"Error getting filter options: {e}")
            return {
                'brands': [],
                'types': [],
                'fuel_types': [],
                'locations': [],
                'year_range': {'min': 2020, 'max': 2024},
                'price_range': {'min': 0.0, 'max': 1000.0}
            }
        finally:
            cursor.close()

    def verify_user(self, email, password_hash):
        try:
            self.ensure_connection()
            cursor = self.connection.cursor(dictionary=True)
            query = """
                SELECT user_id, first_name, last_name, email, roles_role_id
                FROM user
                WHERE email = %s AND password_hash = %s
            """
            cursor.execute(query, (email, password_hash))
            user = cursor.fetchone()
            return user if user else None
        except Error as e:
            print(f"Error verifying user: {e}")
            return None
        finally:
            cursor.close()

    def get_document_types(self):
        try:
            self.ensure_connection()
            cursor = self.connection.cursor()
            query = "SELECT DISTINCT doc_name FROM document ORDER BY doc_name"
            cursor.execute(query)
            doc_types = [row[0] for row in cursor.fetchall()]
            if not doc_types:  # If no documents exist yet, return default types
                return ["Government ID", "Driver's License", "Passport"]
            return doc_types + ["Other"]
        except Error as e:
            print(f"Error fetching document types: {e}")
            return ["Government ID", "Driver's License", "Passport", "Other"]
        finally:
            cursor.close()

    def create_user(self, first_name, last_name, email, phone, password_hash, pesel_no, doc_name, doc_number):
        cursor = None
        try:
            self.ensure_connection()
            cursor = self.connection.cursor(dictionary=True)
            
            # First check if email already exists
            check_query = "SELECT user_id FROM user WHERE email = %s"
            cursor.execute(check_query, (email,))
            if cursor.fetchone():
                return False, "Email already exists"

            # Disable autocommit for transaction
            self.connection.autocommit = False
            
            # Create document entry
            doc_query = "INSERT INTO document (doc_name, doc_number) VALUES (%s, %s)"
            cursor.execute(doc_query, (doc_name, doc_number))
            doc_id = cursor.lastrowid

            # Create new user with role_id 1 (default user role)
            insert_query = """
                INSERT INTO user (
                    first_name, last_name, email, phone_number,
                    password_hash, created_at, roles_role_id, pesel_no,
                    document_doc_id
                ) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
            """
            values = (
                first_name, last_name, email, phone,
                password_hash, datetime.now(), 1,  # Role 1 for default user role
                pesel_no, doc_id
            )
            cursor.execute(insert_query, values)
            
            # Commit transaction
            self.connection.commit()
            
            # Re-enable autocommit
            self.connection.autocommit = True
            
            return True, "User created successfully"
        except Error as e:
            # Rollback in case of error
            if self.connection and self.connection.is_connected():
                try:
                    self.connection.rollback()
                except:
                    pass
            print(f"Error creating user: {e}")
            return False, str(e)
        finally:
            if cursor:
                cursor.close()
            # Always ensure we're back in autocommit mode
            if self.connection and self.connection.is_connected():
                self.connection.autocommit = True

    def close(self):
        if self.connection and self.connection.is_connected():
            try:
                self.connection.rollback()  # Rollback any pending transaction
            except:
                pass
            self.connection.close()

    def get_payment_method_id(self, method_name):
        try:
            cursor = self.connection.cursor()
            query = "SELECT method_id FROM payment_method WHERE method_name = %s"
            cursor.execute(query, (method_name,))
            result = cursor.fetchone()
            return result[0] if result else None
        except Error as e:
            print(f"Error getting payment method ID: {e}")
            return None
        finally:
            cursor.close()

    def create_rental(self, start_date, end_date, total_cost, user_id, car_id, rental_period, payment_method):
        cursor = None
        try:
            self.ensure_connection()
            cursor = self.connection.cursor()
            
            # Start transaction
            self.connection.start_transaction()
            
            # Create rental record
            rental_query = """
                INSERT INTO rental (
                    start_date, end_date, total_cost, 
                    rental_status_status_id, user_user_id, 
                    car_car_id, rental_period
                ) VALUES (%s, %s, %s, %s, %s, %s, %s)
            """
            rental_values = (
                start_date, end_date, total_cost,
                1,  # Status 1 for 'Active'
                user_id, car_id, rental_period
            )
            cursor.execute(rental_query, rental_values)
            rental_id = cursor.lastrowid
            
            # Update car status to 'Rented' (status_id = 2)
            update_car_query = """
                UPDATE car 
                SET car_status_status_id = 2 
                WHERE car_id = %s
            """
            cursor.execute(update_car_query, (car_id,))
            
            # Create payment record
            payment_method_id = self.get_payment_method_id(payment_method)
            if not payment_method_id:
                raise Exception("Invalid payment method")
                
            payment_query = """
                INSERT INTO payment (
                    amount, payment_date, payment_method_method_id,
                    paymnet_status_status_id, rental_rental_id
                ) VALUES (%s, NOW(), %s, %s, %s)
            """
            payment_values = (
                total_cost,
                payment_method_id,
                1,  # Status 1 for 'Pending'
                rental_id
            )
            cursor.execute(payment_query, payment_values)
            
            # Commit transaction
            self.connection.commit()
            return True
            
        except Error as e:
            # Rollback in case of error
            if self.connection and self.connection.is_connected():
                self.connection.rollback()
            print(f"Error creating rental: {e}")
            return False
        finally:
            if cursor:
                cursor.close()
            # Ensure we're back in autocommit mode
            if self.connection and self.connection.is_connected():
                self.connection.autocommit = True 

    def get_user_current_orders(self, user_id):
        try:
            cursor = self.connection.cursor(dictionary=True)
            query = """
                SELECT DISTINCT 
                    r.rental_id, r.start_date, r.end_date, r.total_cost, 
                    r.rental_status_status_id, r.rental_period,
                    c.car_id, c.daily_rate,
                    cb.brand_name, m.model_name,
                    COALESCE(
                        (SELECT amount FROM payment 
                         WHERE rental_rental_id = r.rental_id 
                         AND paymnet_status_status_id = 1 
                         ORDER BY payment_date DESC LIMIT 1),
                        NULL
                    ) as pending_amount,
                    CASE 
                        WHEN EXISTS (
                            SELECT 1 FROM payment 
                            WHERE rental_rental_id = r.rental_id 
                            AND paymnet_status_status_id = 1
                        ) THEN 1
                        ELSE 2
                    END as payment_status,
                    CASE 
                        WHEN EXISTS (
                            SELECT 1 FROM payment 
                            WHERE rental_rental_id = r.rental_id 
                            AND paymnet_status_status_id = 1
                        ) THEN 'Pending'
                        ELSE 'Paid'
                    END as payment_status_name
                FROM rental r
                JOIN car c ON r.car_car_id = c.car_id
                JOIN car_brands cb ON c.car_brands_brand_id = cb.brand_id
                JOIN model m ON c.model_model_id = m.model_id
                WHERE r.user_user_id = %s 
                AND r.rental_status_status_id IN (1, 4)  # Active or Overdue
                ORDER BY r.start_date DESC
            """
            cursor.execute(query, (user_id,))
            return cursor.fetchall()
        except Error as e:
            print(f"Error fetching current orders: {e}")
            return []
        finally:
            cursor.close()

    def get_user_order_history(self, user_id):
        try:
            cursor = self.connection.cursor(dictionary=True)
            query = """
                SELECT r.*, c.*, cb.brand_name, m.model_name, 
                       p.amount as paid_amount, p.paymnet_status_status_id as payment_status,
                       ps.status_name as payment_status_name,
                       rs.status_name as rental_status
                FROM rental r
                JOIN car c ON r.car_car_id = c.car_id
                JOIN car_brands cb ON c.car_brands_brand_id = cb.brand_id
                JOIN model m ON c.model_model_id = m.model_id
                LEFT JOIN payment p ON r.rental_id = p.rental_rental_id
                LEFT JOIN payment_status ps ON p.paymnet_status_status_id = ps.status_id
                LEFT JOIN rental_status rs ON r.rental_status_status_id = rs.status_id
                WHERE r.user_user_id = %s 
                AND r.rental_status_status_id IN (2, 3)  # Completed or Cancelled
                ORDER BY r.start_date DESC
            """
            cursor.execute(query, (user_id,))
            return cursor.fetchall()
        except Error as e:
            print(f"Error fetching order history: {e}")
            return []
        finally:
            cursor.close()

    def extend_rental(self, rental_id, new_end_date, additional_cost):
        cursor = None
        try:
            self.ensure_connection()
            cursor = self.connection.cursor()
            
            # Start transaction
            self.connection.start_transaction()
            
            # Update rental end date and total cost
            update_query = """
                UPDATE rental 
                SET end_date = %s, 
                    total_cost = total_cost + %s,
                    rental_period = DATEDIFF(%s, start_date)
                WHERE rental_id = %s
            """
            cursor.execute(update_query, (new_end_date, additional_cost, new_end_date, rental_id))
            
            # Create new payment record for the additional cost
            payment_query = """
                INSERT INTO payment (
                    amount, payment_date, payment_method_method_id,
                    paymnet_status_status_id, rental_rental_id
                ) VALUES (%s, NOW(), 1, 1, %s)
            """
            cursor.execute(payment_query, (additional_cost, rental_id))
            
            # Commit transaction
            self.connection.commit()
            return True
            
        except Error as e:
            if self.connection and self.connection.is_connected():
                self.connection.rollback()
            print(f"Error extending rental: {e}")
            return False
        finally:
            if cursor:
                cursor.close()
            if self.connection and self.connection.is_connected():
                self.connection.autocommit = True

    def process_payment(self, rental_id):
        cursor = None
        try:
            self.ensure_connection()
            cursor = self.connection.cursor()
            
            # Start transaction
            self.connection.start_transaction()
            
            # Get car_id for this rental
            cursor.execute("SELECT car_car_id FROM rental WHERE rental_id = %s", (rental_id,))
            car_id = cursor.fetchone()[0]
            
            # Update payment status to completed (status_id = 2)
            payment_query = """
                UPDATE payment 
                SET paymnet_status_status_id = 2,
                    payment_date = NOW()
                WHERE rental_rental_id = %s
                AND paymnet_status_status_id = 1
            """
            cursor.execute(payment_query, (rental_id,))
            
            # Update rental status to completed (status_id = 2)
            rental_query = """
                UPDATE rental 
                SET rental_status_status_id = 2  # 2 for Completed
                WHERE rental_id = %s
            """
            cursor.execute(rental_query, (rental_id,))
            
            # Update car status to available (status_id = 1)
            car_query = """
                UPDATE car 
                SET car_status_status_id = 1  # 1 for Available
                WHERE car_id = %s
            """
            cursor.execute(car_query, (car_id,))
            
            # Commit transaction
            self.connection.commit()
            return True
        except Error as e:
            if self.connection and self.connection.is_connected():
                self.connection.rollback()
            print(f"Error processing payment: {e}")
            return False
        finally:
            if cursor:
                cursor.close()
            if self.connection and self.connection.is_connected():
                self.connection.autocommit = True

    def delete_user_account(self, user_id):
        cursor = None
        try:
            self.ensure_connection()
            cursor = self.connection.cursor()
            
            # Start transaction
            self.connection.start_transaction()
            
            # First, get all rentals for this user
            rental_query = "SELECT rental_id FROM rental WHERE user_user_id = %s"
            cursor.execute(rental_query, (user_id,))
            rental_ids = [row[0] for row in cursor.fetchall()]
            
            # Delete related payments
            if rental_ids:
                payment_query = "DELETE FROM payment WHERE rental_rental_id IN ({})".format(
                    ','.join(['%s'] * len(rental_ids))
                )
                cursor.execute(payment_query, rental_ids)
            
            # Delete rentals
            cursor.execute("DELETE FROM rental WHERE user_user_id = %s", (user_id,))
            
            # Get document ID for this user
            cursor.execute("SELECT document_doc_id FROM user WHERE user_id = %s", (user_id,))
            doc_id = cursor.fetchone()[0]
            
            # Delete user
            cursor.execute("DELETE FROM user WHERE user_id = %s", (user_id,))
            
            # Delete document
            if doc_id:
                cursor.execute("DELETE FROM document WHERE doc_id = %s", (doc_id,))
            
            # Commit transaction
            self.connection.commit()
            return True
            
        except Error as e:
            if self.connection and self.connection.is_connected():
                self.connection.rollback()
            print(f"Error deleting user account: {e}")
            return False
        finally:
            if cursor:
                cursor.close()
            if self.connection and self.connection.is_connected():
                self.connection.autocommit = True 

    def update_overdue_rentals(self):
        """Update rental status to overdue for rentals past their end date"""
        try:
            cursor = self.connection.cursor()
            query = """
                UPDATE rental 
                SET rental_status_status_id = 4  # 4 for Overdue
                WHERE end_date < CURDATE() 
                AND rental_status_status_id = 1  # Only update Active rentals
            """
            cursor.execute(query)
            self.connection.commit()
            return True
        except Error as e:
            print(f"Error updating overdue rentals: {e}")
            return False
        finally:
            cursor.close() 