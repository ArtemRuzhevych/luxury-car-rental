from PyQt6.QtWidgets import (QDialog, QVBoxLayout, QHBoxLayout, QLabel, 
                            QLineEdit, QPushButton, QMessageBox, QComboBox, QScrollArea, QWidget)
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QFont
import hashlib
from database import Database
import os

class LoginDialog(QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.db = Database()
        self.user_data = None  # Initialize user_data
        self.setup_ui()
        
    def setup_ui(self):
        self.setWindowTitle("Login")
        self.setFixedWidth(400)
        layout = QVBoxLayout(self)
        
        # Title
        title = QLabel("Welcome Back")
        title.setFont(QFont("Arial", 20, QFont.Weight.Bold))
        title.setStyleSheet("color: #000000;")
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(title)
        
        # Email
        self.email = QLineEdit()
        self.email.setPlaceholderText("Email")
        self.email.setStyleSheet("""
            QLineEdit {
                padding: 10px;
                border: 1px solid #e0e0e0;
                border-radius: 5px;
                margin: 5px 0;
                background-color: white;
                color: #000000;
            }
        """)
        layout.addWidget(self.email)
        
        # Password
        self.password = QLineEdit()
        self.password.setPlaceholderText("Password")
        self.password.setEchoMode(QLineEdit.EchoMode.Password)
        self.password.setStyleSheet("""
            QLineEdit {
                padding: 10px;
                border: 1px solid #e0e0e0;
                border-radius: 5px;
                margin: 5px 0;
                background-color: white;
                color: #000000;
            }
        """)
        layout.addWidget(self.password)
        
        # Login button
        login_btn = QPushButton("Login")
        login_btn.setStyleSheet("""
            QPushButton {
                background-color: #ff5a5f;
                color: white;
                padding: 10px;
                border: none;
                border-radius: 5px;
                font-weight: bold;
                margin: 10px 0;
            }
            QPushButton:hover {
                background-color: #ff4346;
            }
        """)
        login_btn.clicked.connect(self.login)
        layout.addWidget(login_btn)
        
        # Sign up link
        signup_layout = QHBoxLayout()
        signup_label = QLabel("Don't have an account?")
        signup_btn = QPushButton("Sign Up")
        signup_btn.setStyleSheet("""
            QPushButton {
                background: none;
                border: none;
                color: #ff5a5f;
                text-decoration: underline;
            }
            QPushButton:hover {
                color: #ff4346;
            }
        """)
        signup_btn.clicked.connect(self.show_signup)
        signup_layout.addWidget(signup_label)
        signup_layout.addWidget(signup_btn)
        layout.addLayout(signup_layout)
        
    def login(self):
        email = self.email.text()
        password = self.password.text()
        
        if not email or not password:
            QMessageBox.warning(self, "Error", "Please fill in all fields")
            return
            
        # Hash password
        hashed_password = hashlib.sha256(password.encode()).hexdigest()
        
        # Check credentials
        user = self.db.verify_user(email, hashed_password)
        if user:
            self.user_data = user
            self.accept()
        else:
            QMessageBox.warning(self, "Error", "Invalid email or password")
    
    def verify_credentials(self, email, password_hash):
        return self.db.verify_user(email, password_hash)
    
    def closeEvent(self, event):
        # Clean up database connection
        if hasattr(self, 'db'):
            self.db.close()
        self.reject()
        event.accept()
    
    def show_signup(self):
        self.close()  # Close current dialog
        dialog = SignupDialog(self.parent())
        if dialog.exec() == QDialog.DialogCode.Accepted:
            self.accept()
        else:
            self.reject()  # Reject if signup was cancelled

class SignupDialog(QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.db = Database()
        self.user_data = None
        self.setup_ui()

    def setup_document_section(self, layout):
        # Document Section
        doc_label = QLabel("Document Information")
        doc_label.setStyleSheet("color: #000000; font-weight: bold; font-size: 16px; margin-top: 20px;")
        layout.addWidget(doc_label)

        # Document Type
        doc_type_layout = QHBoxLayout()
        
        self.doc_type = QComboBox()
        doc_types = self.db.get_document_types()
        self.doc_type.addItems(doc_types)
        self.doc_type.setStyleSheet("""
            QComboBox {
                padding: 10px;
                border: 1px solid #e0e0e0;
                border-radius: 5px;
                margin: 5px 0;
                background-color: white;
                color: #000000;
            }
            QComboBox::drop-down {
                border: none;
            }
            QComboBox::down-arrow {
                width: 12px;
                height: 12px;
                margin-right: 15px;
            }
            QComboBox QAbstractItemView {
                border: 1px solid #e0e0e0;
                selection-background-color: #ff5a5f;
                selection-color: white;
                background-color: white;
                color: #000000;
            }
        """)
        self.doc_type.currentTextChanged.connect(self.on_doc_type_changed)
        doc_type_layout.addWidget(self.doc_type)

        # Custom document type input (initially hidden)
        self.custom_doc_type = QLineEdit()
        self.custom_doc_type.setPlaceholderText("Enter Document Type")
        self.custom_doc_type.setStyleSheet("""
            QLineEdit {
                padding: 10px;
                border: 1px solid #e0e0e0;
                border-radius: 5px;
                margin: 5px 0;
                background-color: white;
                color: #000000;
            }
        """)
        self.custom_doc_type.hide()
        doc_type_layout.addWidget(self.custom_doc_type)
        
        layout.addLayout(doc_type_layout)

        # Document Number
        self.doc_number = QLineEdit()
        self.doc_number.setPlaceholderText("Document Number")
        self.doc_number.setStyleSheet("""
            QLineEdit {
                padding: 10px;
                border: 1px solid #e0e0e0;
                border-radius: 5px;
                margin: 5px 0;
                background-color: white;
                color: #000000;
            }
        """)
        layout.addWidget(self.doc_number)

    def on_doc_type_changed(self, text):
        if text == "Other":
            self.custom_doc_type.show()
            self.custom_doc_type.setFocus()
        else:
            self.custom_doc_type.hide()
            self.custom_doc_type.clear()

    def get_document_type(self):
        current_type = self.doc_type.currentText()
        if current_type == "Other":
            return self.custom_doc_type.text().strip()
        return current_type

    def validate_pesel(self, pesel):
        # PESEL validation rules for Poland
        if not pesel.isdigit():
            return False, "PESEL must contain only digits"
        if len(pesel) != 11:
            return False, "PESEL must be exactly 11 digits"
        return True, ""

    def validate_phone(self, phone):
        if not phone.replace(' ', '').isdigit():
            return False, "Phone number must contain only digits and spaces"
        if len(phone.replace(' ', '')) < 6:
            return False, "Phone number is too short"
        return True, ""

    def validate_email(self, email):
        import re
        pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        if not re.match(pattern, email):
            return False, "Invalid email format"
        return True, ""

    def validate_password(self, password):
        if len(password) < 8:
            return False, "Password must be at least 8 characters long"
        if not any(c.isupper() for c in password):
            return False, "Password must contain at least one uppercase letter"
        if not any(c.islower() for c in password):
            return False, "Password must contain at least one lowercase letter"
        if not any(c.isdigit() for c in password):
            return False, "Password must contain at least one number"
        return True, ""

    def validate_document_number(self, doc_type, doc_number):
        if not doc_number:
            return False, "Document number cannot be empty"
        
        if doc_type == "Other":
            # For custom document types, just ensure the number is not empty
            if len(doc_number) < 3:
                return False, "Document number must be at least 3 characters long"
            return True, ""
            
        if doc_type == "Government ID":
            # Polish ID format: ABC123456
            if not (len(doc_number) == 9 and 
                   doc_number[:3].isalpha() and 
                   doc_number[3:].isdigit()):
                return False, "Government ID format should be: ABC123456"
        elif doc_type == "Driver's License":
            # Polish driver's license format: 12345/12/1234
            if not (len(doc_number) >= 11 and '/' in doc_number):
                return False, "Driver's License format should be: 12345/12/1234"
        elif doc_type == "Passport":
            # Passport format: AB1234567
            if not (len(doc_number) == 9 and 
                   doc_number[:2].isalpha() and 
                   doc_number[2:].isdigit()):
                return False, "Passport format should be: AB1234567"
        
        return True, ""

    def setup_ui(self):
        self.setWindowTitle("Sign Up")
        self.setFixedWidth(400)
        layout = QVBoxLayout(self)
        
        # Title
        title = QLabel("Create Account")
        title.setFont(QFont("Arial", 20, QFont.Weight.Bold))
        title.setStyleSheet("color: #000000;")
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(title)

        # Personal Information Section
        personal_info = QLabel("Personal Information")
        personal_info.setStyleSheet("color: #000000; font-weight: bold; font-size: 16px; margin-top: 10px;")
        layout.addWidget(personal_info)
        
        # Name fields in one row
        name_layout = QHBoxLayout()
        
        # First Name
        self.first_name = QLineEdit()
        self.first_name.setPlaceholderText("First Name")
        self.first_name.setStyleSheet("""
            QLineEdit {
                padding: 10px;
                border: 1px solid #e0e0e0;
                border-radius: 5px;
                margin: 5px 0;
                background-color: white;
                color: #000000;
            }
        """)
        name_layout.addWidget(self.first_name)
        
        # Last Name
        self.last_name = QLineEdit()
        self.last_name.setPlaceholderText("Last Name")
        self.last_name.setStyleSheet("""
            QLineEdit {
                padding: 10px;
                border: 1px solid #e0e0e0;
                border-radius: 5px;
                margin: 5px 0;
                background-color: white;
                color: #000000;
            }
        """)
        name_layout.addWidget(self.last_name)
        layout.addLayout(name_layout)
        
        # Email
        self.email = QLineEdit()
        self.email.setPlaceholderText("Email")
        self.email.setStyleSheet("""
            QLineEdit {
                padding: 10px;
                border: 1px solid #e0e0e0;
                border-radius: 5px;
                margin: 5px 0;
                background-color: white;
                color: #000000;
            }
        """)
        layout.addWidget(self.email)
        
        # PESEL number
        self.pesel = QLineEdit()
        self.pesel.setPlaceholderText("PESEL Number")
        self.pesel.setStyleSheet("""
            QLineEdit {
                padding: 10px;
                border: 1px solid #e0e0e0;
                border-radius: 5px;
                margin: 5px 0;
                background-color: white;
                color: #000000;
            }
        """)
        layout.addWidget(self.pesel)
        
        # Phone number with country code
        phone_layout = QHBoxLayout()
        
        # Country code combo box
        self.country_code = QComboBox()
        european_codes = [
            "+48 (PL)", "+355 (AL)", "+376 (AD)", "+43 (AT)", "+375 (BY)", "+32 (BE)",
            "+387 (BA)", "+359 (BG)", "+385 (HR)", "+357 (CY)", "+420 (CZ)", 
            "+45 (DK)", "+372 (EE)", "+358 (FI)", "+33 (FR)", "+995 (GE)", 
            "+49 (DE)", "+30 (GR)", "+36 (HU)", "+354 (IS)", "+353 (IE)", 
            "+39 (IT)", "+371 (LV)", "+423 (LI)", "+370 (LT)", "+352 (LU)", 
            "+356 (MT)", "+373 (MD)", "+377 (MC)", "+382 (ME)", "+31 (NL)", 
            "+389 (MK)", "+47 (NO)", "+351 (PT)", "+40 (RO)", 
            "+378 (SM)", "+381 (RS)", "+421 (SK)", "+386 (SI)", 
            "+34 (ES)", "+46 (SE)", "+41 (CH)", "+380 (UA)", "+44 (GB)", 
            "+379 (VA)"
        ]
        self.country_code.addItems(european_codes)
        self.country_code.setStyleSheet("""
            QComboBox {
                padding: 10px;
                border: 1px solid #e0e0e0;
                border-radius: 5px;
                margin: 5px 0;
                min-width: 120px;
                background-color: white;
                color: #000000;
            }
            QComboBox::drop-down {
                border: none;
                width: 30px;
            }
            QComboBox::down-arrow {
                width: 12px;
                height: 12px;
                margin-right: 15px;
            }
            QComboBox:on {
                border: 2px solid #ff5a5f;
            }
            QComboBox QAbstractItemView {
                border: 1px solid #e0e0e0;
                selection-background-color: #ff5a5f;
                selection-color: white;
                background-color: white;
                color: #000000;
            }
        """)
        phone_layout.addWidget(self.country_code)
        
        # Phone number
        self.phone = QLineEdit()
        self.phone.setPlaceholderText("Phone Number")
        self.phone.setStyleSheet("""
            QLineEdit {
                padding: 10px;
                border: 1px solid #e0e0e0;
                border-radius: 5px;
                margin: 5px 0;
                background-color: white;
                color: #000000;
            }
        """)
        phone_layout.addWidget(self.phone)
        layout.addLayout(phone_layout)
        
        # Password fields
        password_layout = QHBoxLayout()
        
        # Password
        self.password = QLineEdit()
        self.password.setPlaceholderText("Password")
        self.password.setEchoMode(QLineEdit.EchoMode.Password)
        self.password.setStyleSheet("""
            QLineEdit {
                padding: 10px;
                border: 1px solid #e0e0e0;
                border-radius: 5px;
                margin: 5px 0;
                background-color: white;
                color: #000000;
            }
        """)
        password_layout.addWidget(self.password)
        
        # Confirm Password
        self.confirm_password = QLineEdit()
        self.confirm_password.setPlaceholderText("Confirm Password")
        self.confirm_password.setEchoMode(QLineEdit.EchoMode.Password)
        self.confirm_password.setStyleSheet("""
            QLineEdit {
                padding: 10px;
                border: 1px solid #e0e0e0;
                border-radius: 5px;
                margin: 5px 0;
                background-color: white;
                color: #000000;
            }
        """)
        password_layout.addWidget(self.confirm_password)
        layout.addLayout(password_layout)

        # Replace the old document section with the new one
        self.setup_document_section(layout)

        # Sign Up button
        signup_btn = QPushButton("Sign Up")
        signup_btn.setStyleSheet("""
            QPushButton {
                background-color: #ff5a5f;
                color: white;
                padding: 12px;
                border: none;
                border-radius: 5px;
                font-weight: bold;
                margin: 10px 0;
                font-size: 14px;
            }
            QPushButton:hover {
                background-color: #ff4346;
            }
        """)
        signup_btn.clicked.connect(self.signup)
        layout.addWidget(signup_btn)
        
        # Login link
        login_layout = QHBoxLayout()
        login_label = QLabel("Already have an account?")
        login_btn = QPushButton("Login")
        login_btn.setStyleSheet("""
            QPushButton {
                background: none;
                border: none;
                color: #ff5a5f;
                text-decoration: underline;
            }
            QPushButton:hover {
                color: #ff4346;
            }
        """)
        login_btn.clicked.connect(self.show_login)
        login_layout.addWidget(login_label)
        login_layout.addWidget(login_btn)
        layout.addLayout(login_layout)

    def validate_pesel(self, pesel):
        # PESEL validation rules for Poland
        if not pesel.isdigit():
            return False, "PESEL must contain only digits"
        if len(pesel) != 11:
            return False, "PESEL must be exactly 11 digits"
        return True, ""

    def validate_phone(self, phone):
        if not phone.replace(' ', '').isdigit():
            return False, "Phone number must contain only digits and spaces"
        if len(phone.replace(' ', '')) < 6:
            return False, "Phone number is too short"
        return True, ""

    def validate_email(self, email):
        import re
        pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        if not re.match(pattern, email):
            return False, "Invalid email format"
        return True, ""

    def validate_password(self, password):
        if len(password) < 8:
            return False, "Password must be at least 8 characters long"
        if not any(c.isupper() for c in password):
            return False, "Password must contain at least one uppercase letter"
        if not any(c.islower() for c in password):
            return False, "Password must contain at least one lowercase letter"
        if not any(c.isdigit() for c in password):
            return False, "Password must contain at least one number"
        return True, ""

    def signup(self):
        # Get all field values
        first_name = self.first_name.text().strip()
        last_name = self.last_name.text().strip()
        email = self.email.text().strip()
        phone = self.phone.text().strip()
        pesel = self.pesel.text().strip()
        password = self.password.text()
        confirm_password = self.confirm_password.text()
        doc_type = self.get_document_type()
        doc_number = self.doc_number.text().strip()

        # Validate all fields are filled
        if not all([first_name, last_name, email, phone, pesel, password, confirm_password, doc_number]):
            QMessageBox.warning(self, "Error", "Please fill in all fields")
            return

        # Validate name fields
        if len(first_name) < 2 or len(last_name) < 2:
            QMessageBox.warning(self, "Error", "First and last names must be at least 2 characters long")
            return

        # Validate email
        valid, message = self.validate_email(email)
        if not valid:
            QMessageBox.warning(self, "Error", message)
            return

        # Validate PESEL
        valid, message = self.validate_pesel(pesel)
        if not valid:
            QMessageBox.warning(self, "Error", message)
            return

        # Validate phone
        valid, message = self.validate_phone(phone)
        if not valid:
            QMessageBox.warning(self, "Error", message)
            return

        # Validate password
        valid, message = self.validate_password(password)
        if not valid:
            QMessageBox.warning(self, "Error", message)
            return

        if password != confirm_password:
            QMessageBox.warning(self, "Error", "Passwords do not match")
            return

        # Get and validate document type
        doc_type = self.get_document_type()
        if not doc_type:
            QMessageBox.warning(self, "Error", "Please specify the document type")
            return

        if doc_type == "Other" and not self.custom_doc_type.text().strip():
            QMessageBox.warning(self, "Error", "Please enter the custom document type")
            return

        # Validate document number
        valid, message = self.validate_document_number(doc_type, doc_number)
        if not valid:
            QMessageBox.warning(self, "Error", message)
            return

        # Format phone number with country code
        country_code = self.country_code.currentText().split()[0]  # Get just the code part
        full_phone = f"{country_code}{phone}"

        # Hash password
        password_hash = hashlib.sha256(password.encode()).hexdigest()

        # Create user
        success, message = self.db.create_user(
            first_name,
            last_name,
            email,
            full_phone,
            password_hash,
            pesel,
            doc_type,
            doc_number
        )

        if success:
            QMessageBox.information(self, "Success", "Account created successfully!")
            self.user_data = {
                'email': email,
                'first_name': first_name,
                'last_name': last_name
            }
            self.accept()
        else:
            QMessageBox.warning(self, "Error", message)
    
    def closeEvent(self, event):
        # Clean up database connection
        if hasattr(self, 'db'):
            self.db.close()
        self.reject()
        event.accept()
        
    def show_login(self):
        # Clean up current database connection
        if hasattr(self, 'db'):
            self.db.close()
        self.close()
        dialog = LoginDialog(self.parent())
        result = dialog.exec()
        if result == QDialog.DialogCode.Accepted and dialog.user_data:
            self.user_data = dialog.user_data
            self.accept()
        else:
            self.reject() 