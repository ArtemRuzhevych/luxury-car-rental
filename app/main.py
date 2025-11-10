import sys
import os
from PyQt6.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout, 
                            QHBoxLayout, QLabel, QPushButton, QLineEdit, 
                            QScrollArea, QFrame, QGridLayout, QComboBox,
                            QSlider, QSpinBox, QDoubleSpinBox, QDateEdit,
                            QMessageBox, QDialog, QTabWidget, QGroupBox)
from PyQt6.QtCore import Qt, QSize, QTimer, QDate
from PyQt6.QtGui import QFont, QPixmap
from dotenv import load_dotenv
from database import Database
import requests
from PIL import Image
from io import BytesIO
from auth import LoginDialog, SignupDialog

# Load environment variables
load_dotenv()

class FilterPanel(QFrame):
    def __init__(self, filter_options, main_window=None):
        super().__init__()
        self.filter_options = filter_options
        self.main_window = main_window
        self.setup_ui()
        
    def setup_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(15, 15, 15, 15)
        layout.setSpacing(15)
        
        self.setStyleSheet("""
            QFrame {
                background-color: white;
                border-radius: 10px;
            }
            QLabel {
                color: #000000;
                font-weight: bold;
                font-size: 14px;
            }
            QComboBox {
                padding: 8px;
                border: 1px solid #e0e0e0;
                border-radius: 5px;
                background-color: white;
                min-height: 20px;
                min-width: 200px;
                font-size: 13px;
                color: #000000;
            }
            QComboBox::drop-down {
                border: none;
                width: 30px;
            }
            QComboBox::down-arrow {
                image: url(down_arrow.png);
                width: 12px;
                height: 12px;
                margin-right: 15px;
            }
            QComboBox:on {
                border: 2px solid #ff5a5f;
            }
            QComboBox QAbstractItemView {
                border: 1px solid #e0e0e0;
                color: #000000;
                background-color: white;
                selection-background-color: #ff5a5f;
                selection-color: white;
                outline: none;
            }
            QSpinBox, QDoubleSpinBox {
                padding: 8px;
                border: 1px solid #e0e0e0;
                border-radius: 5px;
                background-color: white;
                min-height: 20px;
                min-width: 80px;
                font-size: 13px;
                color: #000000;
            }
            QSpinBox::up-button, QDoubleSpinBox::up-button {
                width: 25px;
                border: none;
                border-left: 1px solid #e0e0e0;
                background-color: #f5f5f5;
            }
            QSpinBox::down-button, QDoubleSpinBox::down-button {
                width: 25px;
                border: none;
                border-left: 1px solid #e0e0e0;
                background-color: #f5f5f5;
            }
            QSpinBox::up-button:hover, QDoubleSpinBox::up-button:hover,
            QSpinBox::down-button:hover, QDoubleSpinBox::down-button:hover {
                background-color: #e0e0e0;
            }
            QPushButton {
                background-color: #ff5a5f;
                color: white;
                padding: 12px;
                border: none;
                border-radius: 5px;
                font-weight: bold;
                font-size: 14px;
                min-width: 200px;
            }
            QPushButton:hover {
                background-color: #ff4346;
            }
            QScrollBar:vertical {
                border: none;
                background: #f0f0f0;
                width: 8px;
                margin: 0px;
            }
            QScrollBar::handle:vertical {
                background: #c0c0c0;
                border-radius: 4px;
                min-height: 20px;
            }
            QScrollBar::handle:vertical:hover {
                background: #a0a0a0;
            }
            QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {
                height: 0px;
            }
            QScrollBar::add-page:vertical, QScrollBar::sub-page:vertical {
                background: none;
            }
        """)
        
        # Brand filter
        layout.addWidget(QLabel("Brand"))
        self.brand_combo = QComboBox()
        self.brand_combo.setMaxVisibleItems(10)
        self.brand_combo.addItem("All Brands")
        self.brand_combo.addItems(self.filter_options.get('brands', []))
        layout.addWidget(self.brand_combo)
        
        # Type filter
        layout.addWidget(QLabel("Type"))
        self.type_combo = QComboBox()
        self.type_combo.setMaxVisibleItems(10)
        self.type_combo.addItem("All Types")
        self.type_combo.addItems(self.filter_options.get('types', []))
        layout.addWidget(self.type_combo)
        
        # Fuel type filter
        layout.addWidget(QLabel("Fuel Type"))
        self.fuel_combo = QComboBox()
        self.fuel_combo.setMaxVisibleItems(10)
        self.fuel_combo.addItem("All Fuel Types")
        self.fuel_combo.addItems(self.filter_options.get('fuel_types', []))
        layout.addWidget(self.fuel_combo)
        
        # Location filter
        layout.addWidget(QLabel("Location"))
        self.location_combo = QComboBox()
        self.location_combo.setMaxVisibleItems(10)
        self.location_combo.addItem("All Locations")
        self.location_combo.addItems(self.filter_options.get('locations', []))
        layout.addWidget(self.location_combo)
        
        # Year range
        year_range = self.filter_options.get('year_range', {'min': 1990, 'max': 2024})
        layout.addWidget(QLabel("Year Range"))
        year_layout = QHBoxLayout()
        year_layout.setSpacing(10)
        
        self.min_year = QSpinBox()
        self.min_year.setRange(1990, year_range['max'])
        self.min_year.setValue(1990)
        self.min_year.setButtonSymbols(QSpinBox.ButtonSymbols.UpDownArrows)
        
        self.max_year = QSpinBox()
        self.max_year.setRange(1990, year_range['max'])
        self.max_year.setValue(year_range['max'])
        self.max_year.setButtonSymbols(QSpinBox.ButtonSymbols.UpDownArrows)
        
        year_layout.addWidget(self.min_year)
        year_layout.addWidget(QLabel("-"))
        year_layout.addWidget(self.max_year)
        layout.addLayout(year_layout)
        
        # Price range
        price_range = self.filter_options.get('price_range', {'min': 0.0, 'max': 1000.0})
        layout.addWidget(QLabel("Daily Rate Range"))
        price_layout = QHBoxLayout()
        price_layout.setSpacing(10)
        
        self.min_price = QDoubleSpinBox()
        self.min_price.setRange(price_range['min'], price_range['max'])
        self.min_price.setValue(price_range['min'])
        self.min_price.setPrefix("$")
        self.min_price.setButtonSymbols(QDoubleSpinBox.ButtonSymbols.UpDownArrows)
        
        self.max_price = QDoubleSpinBox()
        self.max_price.setRange(price_range['min'], price_range['max'])
        self.max_price.setValue(price_range['max'])
        self.max_price.setPrefix("$")
        self.max_price.setButtonSymbols(QDoubleSpinBox.ButtonSymbols.UpDownArrows)
        
        price_layout.addWidget(self.min_price)
        price_layout.addWidget(QLabel("-"))
        price_layout.addWidget(self.max_price)
        layout.addLayout(price_layout)
        
        layout.addSpacing(10)
        
        # Apply filters button
        self.apply_btn = QPushButton("Apply Filters")
        self.apply_btn.clicked.connect(self.apply_filters)
        layout.addWidget(self.apply_btn)
        
        # Reset filters button
        self.reset_btn = QPushButton("Reset Filters")
        self.reset_btn.setStyleSheet("""
            QPushButton {
                background-color: #666666;
                color: white;
                padding: 12px;
                border: none;
                border-radius: 5px;
                font-weight: bold;
                font-size: 14px;
                min-width: 200px;
            }
            QPushButton:hover {
                background-color: #555555;
            }
        """)
        self.reset_btn.clicked.connect(self.reset_filters)
        layout.addWidget(self.reset_btn)
        
        # Add stretch to push everything to the top
        layout.addStretch()
    
    def get_filters(self):
        filters = {}
        
        # Only add filters that are actually selected
        brand_text = self.brand_combo.currentText()
        if brand_text and brand_text != "All Brands":
            filters['brand'] = brand_text
        
        type_text = self.type_combo.currentText()
        if type_text and type_text != "All Types":
            filters['type'] = type_text
        
        fuel_text = self.fuel_combo.currentText()
        if fuel_text and fuel_text != "All Fuel Types":
            filters['fuel'] = fuel_text
        
        location_text = self.location_combo.currentText()
        if location_text and location_text != "All Locations":
            filters['location'] = location_text
        
        # Always include year and price range filters
        filters['min_year'] = self.min_year.value()
        filters['max_year'] = self.max_year.value()
        filters['min_price'] = float(self.min_price.value())
        filters['max_price'] = float(self.max_price.value())
        
        return filters
    
    def apply_filters(self):
        filters = self.get_filters()
        if self.main_window:
            self.main_window.apply_filters(filters)
    
    def reset_filters(self):
        # Reset all combo boxes
        self.brand_combo.setCurrentText("All Brands")
        self.type_combo.setCurrentText("All Types")
        self.fuel_combo.setCurrentText("All Fuel Types")
        self.location_combo.setCurrentText("All Locations")
        
        # Reset ranges to their initial values
        year_range = self.filter_options.get('year_range', {'min': 1990, 'max': 2024})
        self.min_year.setValue(year_range['min'])
        self.max_year.setValue(year_range['max'])
        
        price_range = self.filter_options.get('price_range', {'min': 0.0, 'max': 1000.0})
        self.min_price.setValue(price_range['min'])
        self.max_price.setValue(price_range['max'])
        
        # Apply the reset filters
        self.apply_filters()

class RentalDialog(QDialog):
    def __init__(self, car_data, user_data, parent=None):
        super().__init__(parent)
        self.car_data = car_data
        self.user_data = user_data
        self.db = Database()
        self.setup_ui()
        
    def setup_ui(self):
        self.setWindowTitle("Book a Car")
        self.setFixedWidth(400)
        layout = QVBoxLayout(self)
        
        # Car details section
        car_details = QLabel(f"{self.car_data['brand_name']} {self.car_data['model_name']}")
        car_details.setFont(QFont("Arial", 18, QFont.Weight.Bold))
        car_details.setStyleSheet("color: #000000; margin-bottom: 10px;")
        layout.addWidget(car_details)
        
        # Daily rate
        rate_label = QLabel(f"Daily Rate: ${self.car_data['daily_rate']}")
        rate_label.setStyleSheet("color: #ff5a5f; font-size: 16px; font-weight: bold;")
        layout.addWidget(rate_label)
        
        # Rental period section
        period_label = QLabel("Rental Period")
        period_label.setStyleSheet("color: #000000; font-weight: bold; font-size: 14px; margin-top: 20px;")
        layout.addWidget(period_label)
        
        # Date selection
        date_layout = QGridLayout()
        
        # Start date
        start_date_label = QLabel("Start Date:")
        self.start_date = QDateEdit()
        self.start_date.setCalendarPopup(True)
        self.start_date.setMinimumDate(QDate.currentDate())
        self.start_date.setDate(QDate.currentDate())
        self.start_date.setStyleSheet("color: #000000;")
        date_layout.addWidget(start_date_label, 0, 0)
        date_layout.addWidget(self.start_date, 0, 1)
        
        # End date
        end_date_label = QLabel("End Date:")
        self.end_date = QDateEdit()
        self.end_date.setCalendarPopup(True)
        self.end_date.setMinimumDate(QDate.currentDate().addDays(1))
        self.end_date.setDate(QDate.currentDate().addDays(1))
        self.end_date.setStyleSheet("color: #000000;")
        date_layout.addWidget(end_date_label, 1, 0)
        date_layout.addWidget(self.end_date, 1, 1)
        
        layout.addLayout(date_layout)
        
        # Connect date change signals
        self.start_date.dateChanged.connect(self.update_total_cost)
        self.end_date.dateChanged.connect(self.update_total_cost)
        
        # Payment method section
        payment_label = QLabel("Payment Method")
        payment_label.setStyleSheet("color: #000000; font-weight: bold; font-size: 14px; margin-top: 20px;")
        layout.addWidget(payment_label)
        
        self.payment_method = QComboBox()
        self.payment_method.addItems([
            "Credit Card",
            "Debit Card",
            "Bank Transfer",
            "Digital Wallet"
        ])
        self.payment_method.setStyleSheet("""
            QComboBox {
                padding: 10px;
                border: 1px solid #e0e0e0;
                border-radius: 5px;
                margin: 5px 0;
                background-color: white;
                color: #000000;
            }
        """)
        layout.addWidget(self.payment_method)
        
        # Total cost section
        self.total_label = QLabel()
        self.total_label.setStyleSheet("color: #000000; font-weight: bold; font-size: 16px; margin-top: 20px;")
        layout.addWidget(self.total_label)
        self.update_total_cost()
        
        # Book button
        book_btn = QPushButton("Confirm Booking")
        book_btn.setStyleSheet("""
            QPushButton {
                background-color: #ff5a5f;
                color: white;
                padding: 12px;
                border: none;
                border-radius: 5px;
                font-weight: bold;
                font-size: 14px;
                margin-top: 20px;
            }
            QPushButton:hover {
                background-color: #ff4346;
            }
        """)
        book_btn.clicked.connect(self.process_booking)
        layout.addWidget(book_btn)
    
    def update_total_cost(self):
        start = self.start_date.date()
        end = self.end_date.date()
        days = start.daysTo(end)
        
        if days <= 0:
            self.end_date.setDate(start.addDays(1))
            days = 1
        
        total = days * float(self.car_data['daily_rate'])
        self.total_label.setText(f"Total Cost: ${total:.2f}")
        self.rental_days = days
        self.total_cost = total
    
    def process_booking(self):
        # Get the selected dates
        start_date = self.start_date.date().toString("yyyy-MM-dd")
        end_date = self.end_date.date().toString("yyyy-MM-dd")
        
        # Show confirmation dialog
        msg = QMessageBox()
        msg.setIcon(QMessageBox.Icon.Question)
        msg.setText("Confirm Booking")
        msg.setInformativeText(f"Do you want to proceed with booking this car?\n\n"
                             f"Start Date: {start_date}\n"
                             f"End Date: {end_date}\n"
                             f"Total Cost: ${self.total_cost:.2f}")
        msg.setStandardButtons(QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No)
        msg.setDefaultButton(QMessageBox.StandardButton.No)
        
        if msg.exec() == QMessageBox.StandardButton.Yes:
            try:
                # Create rental record in database
                success = self.db.create_rental(
                    start_date=start_date,
                    end_date=end_date,
                    total_cost=self.total_cost,
                    user_id=self.user_data['user_id'],
                    car_id=self.car_data['car_id'],
                    rental_period=self.rental_days,
                    payment_method=self.payment_method.currentText()
                )
                
                if success:
                    QMessageBox.information(self, "Success", "Your booking has been confirmed!")
                    self.accept()
                else:
                    QMessageBox.warning(self, "Error", "Failed to process booking. Please try again.")
            except Exception as e:
                QMessageBox.warning(self, "Error", f"An error occurred: {str(e)}")
        
    def closeEvent(self, event):
        if hasattr(self, 'db'):
            self.db.close()
        event.accept()

class CarCard(QFrame):
    def __init__(self, car_data, parent=None):
        super().__init__(parent)
        self.car_data = car_data
        self.main_window = parent
        self.setup_ui()
        
    def setup_ui(self):
        self.setStyleSheet("""
            CarCard {
                background-color: white;
                border-radius: 10px;
                padding: 15px;
                margin: 5px;
                border: 1px solid #e0e0e0;
            }
            CarCard:hover {
                border: 1px solid #ff5a5f;
            }
            QLabel {
                color: #000000;
            }
        """)
        
        layout = QVBoxLayout(self)
        layout.setSpacing(10)
        
        # Car image
        image = QLabel()
        image.setFixedSize(QSize(280, 180))
        image.setStyleSheet("""
            QLabel {
                background-color: #f7f7f7;
                border-radius: 5px;
                border: 1px solid #e0e0e0;
            }
        """)
        
        if self.car_data.get('image_url') and self.main_window:
            pixmap = self.main_window.load_car_image(self.car_data['image_url'])
            if pixmap:
                image.setPixmap(pixmap)
                image.setScaledContents(True)
            else:
                image.setStyleSheet("background-color: #e0e0e0; border-radius: 5px;")
        else:
            image.setStyleSheet("background-color: #e0e0e0; border-radius: 5px;")
        
        layout.addWidget(image)
        
        # Car details
        brand_model = QLabel(f"{self.car_data['brand_name']} {self.car_data['model_name']}")
        brand_model.setFont(QFont("Arial", 16, QFont.Weight.Bold))
        brand_model.setStyleSheet("color: #000000;")
        layout.addWidget(brand_model)
        
        details = QLabel(f"Type: {self.car_data['type_name']} | Fuel: {self.car_data['fuel_name']}")
        details.setStyleSheet("color: #666666;")
        layout.addWidget(details)
        
        year = QLabel(f"Year: {int(self.car_data['year'])}")
        year.setStyleSheet("color: #666666;")
        layout.addWidget(year)
        
        if self.car_data.get('branch_name'):
            location = QLabel(f"Location: {self.car_data['branch_name']}")
            location.setStyleSheet("color: #666666;")
            layout.addWidget(location)
        
        price = QLabel(f"{self.car_data['daily_rate']} PLN/day")
        price.setStyleSheet("color: #ff5a5f; font-weight: bold; font-size: 18px;")
        layout.addWidget(price)
        
        # Book button
        book_button = QPushButton("Book Now")
        book_button.setStyleSheet("""
            QPushButton {
                background-color: #ff5a5f;
                color: white;
                padding: 12px;
                border: none;
                border-radius: 5px;
                font-weight: bold;
                font-size: 14px;
            }
            QPushButton:hover {
                background-color: #ff4346;
            }
        """)
        book_button.clicked.connect(self.show_rental_dialog)
        layout.addWidget(book_button)

    def show_rental_dialog(self):
        if not self.main_window.user:
            QMessageBox.information(self, "Login Required", 
                                  "Please log in to book a car.")
            self.main_window.show_login()
            return
        
        dialog = RentalDialog(self.car_data, self.main_window.user, self)
        if dialog.exec() == QDialog.DialogCode.Accepted:
            # Refresh the car list after successful booking
            self.main_window.load_cars()

class PaymentDialog(QDialog):
    def __init__(self, rental_data, parent=None):
        super().__init__(parent)
        self.rental_data = rental_data
        self.db = Database()
        self.setup_ui()
        
    def setup_ui(self):
        self.setWindowTitle("Complete Payment")
        self.setFixedWidth(400)
        layout = QVBoxLayout(self)
        
        # Order details
        car_details = QLabel(f"{self.rental_data['brand_name']} {self.rental_data['model_name']}")
        car_details.setFont(QFont("Arial", 16, QFont.Weight.Bold))
        car_details.setStyleSheet("color: #000000;")
        layout.addWidget(car_details)
        
        # Amount to pay
        amount = QLabel(f"Amount to Pay: ${self.rental_data['total_cost']}")
        amount.setStyleSheet("color: #ff5a5f; font-size: 18px; font-weight: bold; margin: 20px 0;")
        layout.addWidget(amount)
        
        # Confirm button
        confirm_btn = QPushButton("Confirm Payment")
        confirm_btn.setStyleSheet("""
            QPushButton {
                background-color: #ff5a5f;
                color: white;
                padding: 12px;
                border: none;
                border-radius: 5px;
                font-weight: bold;
                font-size: 14px;
            }
            QPushButton:hover {
                background-color: #ff4346;
            }
        """)
        confirm_btn.clicked.connect(self.process_payment)
        layout.addWidget(confirm_btn)
        
    def process_payment(self):
        if self.db.process_payment(self.rental_data['rental_id']):
            QMessageBox.information(self, "Success", "Payment processed successfully!")
            
            # Refresh the main window's car list since a car might be available now
            if isinstance(self.parent(), UserMenuDialog) and self.parent().main_window:
                self.parent().main_window.load_cars()
            
            self.accept()
        else:
            QMessageBox.warning(self, "Error", "Failed to process payment. Please try again.")
    
    def closeEvent(self, event):
        if hasattr(self, 'db'):
            self.db.close()
        event.accept()

class ExtendRentalDialog(QDialog):
    def __init__(self, rental_data, parent=None):
        super().__init__(parent)
        self.rental_data = rental_data
        self.db = Database()
        self.setup_ui()
        
    def setup_ui(self):
        self.setWindowTitle("Extend Rental")
        self.setFixedWidth(400)
        layout = QVBoxLayout(self)
        
        # Car details
        car_details = QLabel(f"{self.rental_data['brand_name']} {self.rental_data['model_name']}")
        car_details.setFont(QFont("Arial", 16, QFont.Weight.Bold))
        car_details.setStyleSheet("color: #000000;")
        layout.addWidget(car_details)
        
        # Current end date
        current_end = QLabel(f"Current End Date: {self.rental_data['end_date']}")
        current_end.setStyleSheet("color: #666666; margin-top: 10px;")
        layout.addWidget(current_end)
        
        # New end date selection
        date_label = QLabel("New End Date:")
        date_label.setStyleSheet("color: #000000; font-weight: bold; margin-top: 20px;")
        layout.addWidget(date_label)
        
        self.end_date = QDateEdit()
        self.end_date.setCalendarPopup(True)
        
        # Parse the current end date
        try:
            # Try to parse MySQL date format (YYYY-MM-DD)
            date_parts = str(self.rental_data['end_date']).split('-')
            current_end_date = QDate(int(date_parts[0]), int(date_parts[1]), int(date_parts[2]))
        except (IndexError, ValueError):
            # Fallback to current date if parsing fails
            current_end_date = QDate.currentDate()
        
        self.end_date.setMinimumDate(current_end_date.addDays(1))
        self.end_date.setDate(current_end_date.addDays(1))
        self.end_date.setStyleSheet("""
            QDateEdit {
                padding: 8px;
                border: 1px solid #e0e0e0;
                border-radius: 5px;
                color: #000000;
            }
        """)
        layout.addWidget(self.end_date)
        
        # Additional cost
        self.cost_label = QLabel()
        self.cost_label.setStyleSheet("color: #ff5a5f; font-size: 16px; font-weight: bold; margin-top: 20px;")
        layout.addWidget(self.cost_label)
        
        # Update cost when date changes
        self.end_date.dateChanged.connect(self.update_cost)
        self.update_cost()
        
        # Confirm button
        confirm_btn = QPushButton("Confirm Extension")
        confirm_btn.setStyleSheet("""
            QPushButton {
                background-color: #ff5a5f;
                color: white;
                padding: 12px;
                border: none;
                border-radius: 5px;
                font-weight: bold;
                font-size: 14px;
                margin-top: 20px;
            }
            QPushButton:hover {
                background-color: #ff4346;
            }
        """)
        confirm_btn.clicked.connect(self.extend_rental)
        layout.addWidget(confirm_btn)
    
    def update_cost(self):
        try:
            # Parse the current end date
            date_parts = str(self.rental_data['end_date']).split('-')
            current_end = QDate(int(date_parts[0]), int(date_parts[1]), int(date_parts[2]))
            
            new_end = self.end_date.date()
            additional_days = current_end.daysTo(new_end)
            self.additional_cost = additional_days * float(self.rental_data['daily_rate'])
            self.cost_label.setText(f"Additional Cost: ${self.additional_cost:.2f}")
        except (IndexError, ValueError) as e:
            print(f"Error calculating cost: {e}")
            self.cost_label.setText("Error calculating cost")
    
    def extend_rental(self):
        try:
            new_end_date = self.end_date.date().toString("yyyy-MM-dd")
            if self.db.extend_rental(self.rental_data['rental_id'], new_end_date, self.additional_cost):
                QMessageBox.information(self, "Success", "Rental period extended successfully!")
                self.accept()
            else:
                QMessageBox.warning(self, "Error", "Failed to extend rental. Please try again.")
        except Exception as e:
            QMessageBox.warning(self, "Error", f"An error occurred: {str(e)}")
    
    def closeEvent(self, event):
        if hasattr(self, 'db'):
            self.db.close()
        event.accept()

class UserMenuDialog(QDialog):
    def __init__(self, user_data, parent=None):
        super().__init__(parent)
        self.user_data = user_data
        self.db = Database()
        self.main_window = parent
        self.setup_ui()
        self.load_orders()
        
    def setup_ui(self):
        self.setWindowTitle("User Menu")
        self.setMinimumWidth(800)
        self.setMinimumHeight(600)
        layout = QVBoxLayout(self)
        layout.setContentsMargins(20, 20, 20, 20)
        layout.setSpacing(20)
        
        # User info header
        header = QLabel(f"Welcome, {self.user_data['first_name']} {self.user_data['last_name']}")
        header.setFont(QFont("Arial", 24, QFont.Weight.Bold))
        header.setStyleSheet("color: #000000; margin-bottom: 20px;")
        layout.addWidget(header)
        
        # Tab widget for different sections
        tabs = QTabWidget()
        tabs.setStyleSheet("""
            QTabWidget::pane {
                border: 1px solid #e0e0e0;
                background: white;
                border-radius: 5px;
            }
            QTabBar::tab {
                background: #f7f7f7;
                padding: 12px 20px;
                border: 1px solid #e0e0e0;
                border-bottom: none;
                margin-right: 2px;
                color: #666666;
                font-weight: bold;
            }
            QTabBar::tab:selected {
                background: white;
                color: #ff5a5f;
                border-bottom: none;
            }
        """)
        
        # Current Orders tab
        current_orders_tab = QWidget()
        current_orders_scroll = QScrollArea()
        current_orders_scroll.setWidgetResizable(True)
        current_orders_scroll.setStyleSheet("""
            QScrollArea {
                border: none;
                background: white;
            }
            QScrollBar:vertical {
                border: none;
                background: #f0f0f0;
                width: 8px;
                margin: 0px;
            }
            QScrollBar::handle:vertical {
                background: #c0c0c0;
                border-radius: 4px;
                min-height: 20px;
            }
            QScrollBar::handle:vertical:hover {
                background: #a0a0a0;
            }
            QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {
                height: 0px;
            }
        """)
        
        current_orders_widget = QWidget()
        self.current_orders_layout = QVBoxLayout(current_orders_widget)
        self.current_orders_layout.setContentsMargins(20, 20, 20, 20)
        self.current_orders_layout.setSpacing(15)
        current_orders_scroll.setWidget(current_orders_widget)
        
        current_orders_container = QVBoxLayout(current_orders_tab)
        current_orders_container.setContentsMargins(0, 0, 0, 0)
        current_orders_container.addWidget(current_orders_scroll)
        
        tabs.addTab(current_orders_tab, "Current Orders")
        
        # Order History tab
        history_tab = QWidget()
        history_scroll = QScrollArea()
        history_scroll.setWidgetResizable(True)
        history_scroll.setStyleSheet("""
            QScrollArea {
                border: none;
                background: white;
            }
        """)
        
        history_widget = QWidget()
        self.history_layout = QVBoxLayout(history_widget)
        self.history_layout.setContentsMargins(20, 20, 20, 20)
        self.history_layout.setSpacing(15)
        history_scroll.setWidget(history_widget)
        
        history_container = QVBoxLayout(history_tab)
        history_container.setContentsMargins(0, 0, 0, 0)
        history_container.addWidget(history_scroll)
        
        tabs.addTab(history_tab, "Order History")
        
        layout.addWidget(tabs)
        
        # Account actions
        actions_group = QGroupBox("Account Actions")
        actions_group.setStyleSheet("""
            QGroupBox {
                background-color: white;
                border: 1px solid #e0e0e0;
                border-radius: 5px;
                margin-top: 20px;
                padding: 15px;
            }
            QGroupBox::title {
                color: #000000;
                font-weight: bold;
                font-size: 14px;
                padding: 5px 10px;
            }
        """)
        actions_layout = QVBoxLayout(actions_group)
        actions_layout.setContentsMargins(15, 20, 15, 15)
        
        # Delete account button
        delete_btn = QPushButton("Delete Account")
        delete_btn.setStyleSheet("""
            QPushButton {
                background-color: #dc3545;
                color: white;
                padding: 12px;
                border: none;
                border-radius: 5px;
                font-weight: bold;
                font-size: 14px;
            }
            QPushButton:hover {
                background-color: #c82333;
            }
        """)
        delete_btn.clicked.connect(self.confirm_delete_account)
        actions_layout.addWidget(delete_btn)
        
        layout.addWidget(actions_group)
    
    def create_order_card(self, order_data, is_current=True):
        card = QFrame()
        card.setStyleSheet("""
            QFrame {
                background-color: white;
                border: 1px solid #e0e0e0;
                border-radius: 10px;
                padding: 20px;
            }
            QFrame:hover {
                border: 1px solid #ff5a5f;
            }
            QLabel {
                color: #000000;
            }
        """)
        card_layout = QVBoxLayout(card)
        card_layout.setSpacing(10)
        
        # Car details
        car_name = QLabel(f"{order_data['brand_name']} {order_data['model_name']}")
        car_name.setFont(QFont("Arial", 16, QFont.Weight.Bold))
        car_name.setStyleSheet("color: #000000;")
        card_layout.addWidget(car_name)
        
        # Rental period
        period = QLabel(f"Period: {order_data['start_date']} to {order_data['end_date']}")
        period.setStyleSheet("color: #666666; font-size: 14px;")
        card_layout.addWidget(period)
        
        # Total cost
        cost = QLabel(f"Total Cost: ${order_data['total_cost']:.2f}")
        cost.setStyleSheet("color: #ff5a5f; font-weight: bold; font-size: 16px;")
        card_layout.addWidget(cost)
        
        if is_current:
            # Payment status
            status = QLabel(f"Payment Status: {order_data.get('payment_status_name', 'Paid')}")
            status.setStyleSheet("color: #666666; font-size: 14px;")
            card_layout.addWidget(status)
            
            # Action buttons
            buttons_layout = QHBoxLayout()
            buttons_layout.setSpacing(10)
            
            if order_data.get('payment_status') == 1:  # If payment is pending
                pay_btn = QPushButton("Pay Now")
                pay_btn.setFixedHeight(36)
                pay_btn.setStyleSheet("""
                    QPushButton {
                        background-color: #28a745;
                        color: white;
                        padding: 8px 20px;
                        border: none;
                        border-radius: 5px;
                        font-weight: bold;
                        font-size: 14px;
                    }
                    QPushButton:hover {
                        background-color: #218838;
                    }
                """)
                pay_btn.clicked.connect(lambda: self.show_payment_dialog(order_data))
                buttons_layout.addWidget(pay_btn)
                
                # Only show extend button if payment is pending
                extend_btn = QPushButton("Extend Rental")
                extend_btn.setFixedHeight(36)
                extend_btn.setStyleSheet("""
                    QPushButton {
                        background-color: #ff5a5f;
                        color: white;
                        padding: 8px 20px;
                        border: none;
                        border-radius: 5px;
                        font-weight: bold;
                        font-size: 14px;
                    }
                    QPushButton:hover {
                        background-color: #ff4346;
                    }
                """)
                extend_btn.clicked.connect(lambda: self.show_extend_dialog(order_data))
                buttons_layout.addWidget(extend_btn)
            
            card_layout.addLayout(buttons_layout)
        else:
            # Show rental status for history
            status = QLabel(f"Status: {order_data['rental_status']}")
            status.setStyleSheet("color: #666666; font-size: 14px;")
            card_layout.addWidget(status)
        
        return card
    
    def load_orders(self):
        # Clear existing layouts
        self.clear_layout(self.current_orders_layout)
        self.clear_layout(self.history_layout)
        
        # Load current orders
        current_orders = self.db.get_user_current_orders(self.user_data['user_id'])
        if current_orders:
            for order in current_orders:
                self.current_orders_layout.addWidget(self.create_order_card(order))
        else:
            no_orders = QLabel("No current orders")
            no_orders.setStyleSheet("color: #666666; padding: 20px;")
            self.current_orders_layout.addWidget(no_orders)
        
        # Load order history
        order_history = self.db.get_user_order_history(self.user_data['user_id'])
        if order_history:
            for order in order_history:
                self.history_layout.addWidget(self.create_order_card(order, is_current=False))
        else:
            no_history = QLabel("No order history")
            no_history.setStyleSheet("color: #666666; padding: 20px;")
            self.history_layout.addWidget(no_history)
        
        # Add stretch to both layouts
        self.current_orders_layout.addStretch()
        self.history_layout.addStretch()
    
    def clear_layout(self, layout):
        while layout.count():
            child = layout.takeAt(0)
            if child.widget():
                child.widget().deleteLater()
    
    def show_payment_dialog(self, rental_data):
        dialog = PaymentDialog(rental_data, self)
        if dialog.exec() == QDialog.DialogCode.Accepted:
            self.load_orders()  # Refresh orders after payment
    
    def show_extend_dialog(self, rental_data):
        dialog = ExtendRentalDialog(rental_data, self)
        if dialog.exec() == QDialog.DialogCode.Accepted:
            self.load_orders()
    
    def confirm_delete_account(self):
        reply = QMessageBox.question(
            self, "Confirm Deletion",
            "Are you sure you want to delete your account? This action cannot be undone.",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
            QMessageBox.StandardButton.No
        )
        
        if reply == QMessageBox.StandardButton.Yes:
            if self.db.delete_user_account(self.user_data['user_id']):
                QMessageBox.information(self, "Success", "Your account has been deleted.")
                self.main_window.user = None
                self.main_window.update_user_menu()
                self.accept()
            else:
                QMessageBox.warning(self, "Error", "Failed to delete account. Please try again.")
    
    def closeEvent(self, event):
        if hasattr(self, 'db'):
            self.db.close()
        event.accept()

class LuxuryCarRental(QMainWindow):
    def __init__(self):
        super().__init__()
        self.db = Database()
        self.user = None
        self.setWindowTitle("Luxury Car Rental")
        self.setMinimumSize(1200, 800)
        self.image_cache = {}  # Add image cache
        
        # Set up timer for checking overdue rentals
        self.overdue_timer = QTimer()
        self.overdue_timer.timeout.connect(self.check_overdue_rentals)
        self.overdue_timer.start(3600000)  # Check every hour (3600000 ms)
        
        self.setup_ui()
        
        # Initial check for overdue rentals
        self.check_overdue_rentals()
    
    def check_overdue_rentals(self):
        """Periodically check and update overdue rentals"""
        if self.db.update_overdue_rentals():
            # If user menu is open, refresh it
            for widget in QApplication.topLevelWidgets():
                if isinstance(widget, UserMenuDialog):
                    widget.load_orders()
    
    def setup_ui(self):
        # Main widget and layout
        main_widget = QWidget()
        self.setCentralWidget(main_widget)
        main_layout = QVBoxLayout(main_widget)
        
        # Header
        header = QFrame()
        header.setStyleSheet("background-color: white; border-bottom: 1px solid #e0e0e0;")
        header_layout = QHBoxLayout(header)
        
        # Logo
        logo = QLabel("Luxury Car Rental")
        logo.setFont(QFont("Arial", 24, QFont.Weight.Bold))
        logo.setStyleSheet("color: #000000;")
        header_layout.addWidget(logo)
        
        # Search bar
        search_container = QFrame()
        search_layout = QHBoxLayout(search_container)
        self.search_bar = QLineEdit()
        self.search_bar.setPlaceholderText("Search for cars...")
        self.search_bar.setMinimumWidth(400)
        self.search_bar.setStyleSheet("""
            QLineEdit {
                padding: 10px;
                border: 1px solid #e0e0e0;
                border-radius: 20px;
                font-size: 14px;
                color: #000000;
                background-color: white;
            }
            QLineEdit:focus {
                border: 2px solid #ff5a5f;
            }
        """)
        
        # Add search delay for performance
        self.search_timer = None
        self.search_bar.textChanged.connect(self.on_search_text_changed)
        search_layout.addWidget(self.search_bar)
        header_layout.addWidget(search_container)
        
        # User menu
        user_container = QFrame()
        user_layout = QHBoxLayout(user_container)
        
        self.user_menu = QPushButton("Sign In")
        self.user_menu.setStyleSheet("""
            QPushButton {
                background-color: #ff5a5f;
                color: white;
                padding: 10px 20px;
                border: none;
                border-radius: 20px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #ff4346;
            }
        """)
        self.user_menu.clicked.connect(self.show_login)
        user_layout.addWidget(self.user_menu)
        
        self.logout_btn = QPushButton("Logout")
        self.logout_btn.setStyleSheet("""
            QPushButton {
                background-color: #666666;
                color: white;
                padding: 10px 20px;
                border: none;
                border-radius: 20px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #555555;
            }
        """)
        self.logout_btn.clicked.connect(self.logout)
        self.logout_btn.hide()
        user_layout.addWidget(self.logout_btn)
        
        header_layout.addWidget(user_container)
        main_layout.addWidget(header)
        
        # Content area with filters
        content_container = QHBoxLayout()
        
        # Filter panel
        filter_options = self.db.get_filter_options()
        self.filter_panel = FilterPanel(filter_options, main_window=self)
        self.filter_panel.setFixedWidth(250)
        content_container.addWidget(self.filter_panel)
        
        # Cars grid
        cars_container = QScrollArea()
        cars_container.setWidgetResizable(True)
        cars_container.setStyleSheet("background-color: #f7f7f7;")
        
        self.content_widget = QWidget()
        content_layout = QVBoxLayout(self.content_widget)
        
        # Featured cars section
        featured_label = QLabel("Available Luxury Cars")
        featured_label.setFont(QFont("Arial", 20, QFont.Weight.Bold))
        featured_label.setStyleSheet("color: #000000;")
        content_layout.addWidget(featured_label)
        
        # Car grid
        self.cars_grid = QGridLayout()
        self.cars_grid.setSpacing(20)
        content_layout.addLayout(self.cars_grid)
        
        # Load initial cars
        self.load_cars()
        
        cars_container.setWidget(self.content_widget)
        content_container.addWidget(cars_container)
        
        main_layout.addLayout(content_container)
    
    def on_search_text_changed(self, text):
        # Cancel previous timer if it exists
        if self.search_timer is not None:
            self.search_timer.stop()
        
        # Create new timer
        self.search_timer = QTimer()
        self.search_timer.setSingleShot(True)
        self.search_timer.timeout.connect(lambda: self.search_cars(text))
        self.search_timer.start(300)  # 300ms delay
    
    def load_car_image(self, url):
        # Check cache first
        if url in self.image_cache:
            return self.image_cache[url]
        
        try:
            response = requests.get(url)
            img = Image.open(BytesIO(response.content))
            img = img.resize((280, 180))
            img_data = BytesIO()
            img.save(img_data, format='PNG')
            pixmap = QPixmap()
            pixmap.loadFromData(img_data.getvalue())
            
            # Cache the pixmap
            self.image_cache[url] = pixmap
            return pixmap
        except Exception as e:
            print(f"Error loading image: {e}")
            return None
    
    def load_cars(self):
        self.clear_cars()
        cars = self.db.get_available_cars()
        self.display_cars(cars)
    
    def clear_cars(self):
        for i in reversed(range(self.cars_grid.count())): 
            self.cars_grid.itemAt(i).widget().setParent(None)
    
    def display_cars(self, cars):
        # Clear existing items
        self.clear_cars()
        
        # Create a widget to hold all cards
        container = QWidget()
        grid_layout = QGridLayout(container)
        grid_layout.setSpacing(20)
        
        row = 0
        col = 0
        for car in cars:
            car_card = CarCard(car, self)  # Pass self as parent
            grid_layout.addWidget(car_card, row, col)
            col += 1
            if col > 2:  # 3 cards per row
                col = 0
                row += 1
        
        # Add empty space at the bottom
        grid_layout.setRowStretch(row + 1, 1)
        
        # Create scroll area if not exists
        if not hasattr(self, 'scroll_area'):
            self.scroll_area = QScrollArea()
            self.scroll_area.setWidgetResizable(True)
            self.scroll_area.setStyleSheet("""
                QScrollArea {
                    border: none;
                    background-color: #f7f7f7;
                }
            """)
        
        # Set the container as the scroll area widget
        self.scroll_area.setWidget(container)
        
        # Clear the cars grid and add the scroll area
        for i in reversed(range(self.cars_grid.count())):
            self.cars_grid.itemAt(i).widget().setParent(None)
        self.cars_grid.addWidget(self.scroll_area, 0, 0, 1, 3)
    
    def search_cars(self, search_term):
        self.clear_cars()
        if search_term.strip():
            cars = self.db.search_cars(search_term)
        else:
            cars = self.db.get_available_cars()
        self.display_cars(cars)
    
    def apply_filters(self, filters):
        self.clear_cars()
        try:
            # Print filters for debugging
            print("Applying filters:", filters)
            
            # Get filtered cars from database
            cars = self.db.filter_cars(filters)
            
            if not cars:
                # Show "No cars found" message
                msg = QLabel("No cars match your filters")
                msg.setStyleSheet("""
                    QLabel {
                        color: #666666;
                        font-size: 16px;
                        padding: 20px;
                        background-color: white;
                        border-radius: 10px;
                    }
                """)
                msg.setAlignment(Qt.AlignmentFlag.AlignCenter)
                self.cars_grid.addWidget(msg, 0, 0, 1, 3)  # Span across all columns
            else:
                self.display_cars(cars)
        except Exception as e:
            print(f"Error applying filters: {e}")
            # Show error message to user
            error_msg = QLabel(f"Error applying filters. Please try again.")
            error_msg.setStyleSheet("""
                QLabel {
                    color: #ff5a5f;
                    font-size: 16px;
                    padding: 20px;
                    background-color: white;
                    border-radius: 10px;
                }
            """)
            error_msg.setAlignment(Qt.AlignmentFlag.AlignCenter)
            self.cars_grid.addWidget(error_msg, 0, 0, 1, 3)  # Span across all columns
    
    def show_login(self):
        dialog = LoginDialog(self)
        if dialog.exec() == LoginDialog.DialogCode.Accepted:
            self.user = dialog.user_data
            self.update_user_menu()
    
    def update_user_menu(self):
        if self.user:
            self.user_menu.setText(f"Welcome, {self.user['first_name']}")
            self.user_menu.setEnabled(True)
            self.user_menu.clicked.disconnect()
            self.user_menu.clicked.connect(self.show_user_menu)
            self.logout_btn.show()
        else:
            self.user_menu.setText("Sign In")
            self.user_menu.setEnabled(True)
            self.user_menu.clicked.disconnect()
            self.user_menu.clicked.connect(self.show_login)
            self.logout_btn.hide()
    
    def show_user_menu(self):
        dialog = UserMenuDialog(self.user, self)
        dialog.exec()
    
    def logout(self):
        self.user = None
        self.update_user_menu()
        self.load_cars()  # Refresh the car list

if __name__ == '__main__':
    app = QApplication(sys.argv)
    
    # Set application style
    app.setStyle('Fusion')
    
    window = LuxuryCarRental()
    window.show()
    sys.exit(app.exec())
