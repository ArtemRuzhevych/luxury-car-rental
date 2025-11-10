# Luxury Car Rental Application

 Desktop application for managing luxury car rentals, built with Python and PyQt6, developed for a university project. This system provides a complete solution for car rental businesses, featuring user authentication, advanced filtering and booking management.

![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![PyQt6](https://img.shields.io/badge/PyQt6-6.0%2B-green)
![MySQL](https://img.shields.io/badge/MySQL-8.0%2B-orange)

## ✨ Features

### Car Management
- **Display available cars** with high-quality images
- **Advanced filtering system** by:
  - Brand (Mercedes-Benz, BMW, Audi, Porsche, etc.)
  - Type (Sedan, SUV, Sports Car, Coupe, Convertible)
  - Fuel type (Petrol, Diesel, Electric, Hybrid)
  - Location/Branch
  - Year range
  - Price range
- **Real-time search** functionality
- **Dynamic updates** when filters are applied

### User Authentication
- Secure **login/signup system**
- **Password hashing** using SHA-256
- **Document verification** (ID, Passport)
- **Session management**
- **Role-based access** (Admin, Manager, Customer)

### Rental Management
- **Interactive booking system** with date selection
- **Real-time availability** checking
- **Multiple payment methods** support
- **Rental extension** functionality
- **Order history** tracking
- **Current orders** management
- **Automatic overdue** rental detection

## 🏗️ Architecture

The application follows a **modular three-tier architecture**:

```
┌─────────────────────────────────────────┐
│     Presentation Layer (PyQt6)          │
│  - Main Window                          │
│  - Login/Signup Dialogs                 │
│  - Rental & Payment Dialogs             │
│  - Filter Panel                         │
└─────────────────────────────────────────┘
                  │
                  ▼
┌─────────────────────────────────────────┐
│     Business Logic Layer                │
│  - Authentication (auth.py)             │
│  - User Management                      │
│  - Rental Processing                    │
└─────────────────────────────────────────┘
                  │
                  ▼
┌─────────────────────────────────────────┐
│     Data Access Layer                   │
│  - Database Connection (database.py)    │
│  - SQL Queries                          │
│  - Connection Pooling                   │
└─────────────────────────────────────────┘
                  │
                  ▼
┌─────────────────────────────────────────┐
│          MySQL Database                 │
│  - Normalized Schema                    │
│  - Relational Tables                    │
└─────────────────────────────────────────┘
```

### Key Components

1. **main.py** - Main application window and UI components
   - Car display grid
   - Filter panel management
   - Search functionality
   - User menu

2. **auth.py** - Authentication system
   - Login dialog
   - Signup dialog with document verification
   - Password hashing
   - User validation

3. **database.py** - Database layer
   - Connection management
   - All SQL queries
   - Data retrieval and manipulation
   - Transaction handling

## 🛠️ Tech Stack

- **Frontend**: PyQt6 (Qt widgets, layouts, styling)
- **Backend**: Python 3.8+
- **Database**: MySQL 8.0+
- **Image Processing**: Pillow (PIL)
- **HTTP Requests**: requests library
- **Environment Management**: python-dotenv
- **Password Security**: hashlib (SHA-256)

## 📦 Prerequisites

Before installation, ensure you have the following installed:

- **Python 3.8 or higher**
- **MySQL 8.0 or higher**
- **pip** (Python package manager)
- **Git** (for cloning the repository)

## 🚀 Installation

### 1. Clone the Repository

```bash
git clone https://github.com/yourusername/luxury-car-rental.git
cd luxury-car-rental
```

### 2. Create Virtual Environment (Recommended)

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Linux/Mac
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

## ⚙️ Configuration

### 1. Create Environment File

Create a `.env` file in the root directory:

```env
# Database Configuration
DB_HOST=localhost
DB_USER=root
DB_PASSWORD=your_mysql_password
DB_NAME=luxury_car_rental
DB_PORT=3306
```

### 2. Update Configuration

- Replace `your_mysql_password` with your actual MySQL password
- Adjust other settings as needed for your environment

## 🗄️ Database Setup

### 1. Create Database and Tables

Run the schema creation script:

```bash
mysql -u root -p < db_schema/rental.sql
```

This will create:
- Database: `luxury_car_rental`
- All necessary tables with proper relationships
- Indexes for optimal performance

### 2. Populate Initial Data

Insert sample data (optional but recommended for testing):

```bash
mysql -u root -p luxury_car_rental < db_schema/data_insert.sql
```

This will populate:
- Sample users (various roles)
- Car brands (Mercedes-Benz, BMW, Audi, Porsche, etc.)
- Car models
- Car types and fuel types
- Branch locations
- Sample car inventory
- Payment methods
- Status types

### Database Schema Overview

**Main Tables:**
- `user` - User accounts and profiles
- `car` - Car inventory
- `rental` - Rental transactions
- `payment` - Payment records
- `branch` - Rental locations

**Reference Tables:**
- `car_brands` - Car manufacturers
- `model` - Car models
- `car_types` - Vehicle categories
- `fuel_types` - Fuel options
- `car_status` - Availability status
- `rental_status` - Rental state
- `payment_methods` - Payment options
- `roles` - User roles
- `document` - ID verification documents

## 🎮 Running the Application

### Windows

```bash
python app/main.py
```

### Linux/Mac

```bash
python3 app/main.py
```

### First Time Login

Use one of the sample accounts from the database:

**Customer Account:**
- Email: `jan.kowalski@email.pl`
- Password: `password123`

**Manager Account:**
- Email: `magdalena.wojcik@email.pl`
- Password: `passwordabc`

**Admin Account:**
- Email: `adam.kowalczyk@email.pl`
- Password: `passworddef`

Or create a new account using the signup dialog.

## 📁 Project Structure

```
Luxury car rental/
│
├── app/
│   ├── main.py              # Main application window and UI
│   ├── auth.py              # Authentication dialogs and logic
│   └── database.py          # Database connection and queries
│
├── db_schema/
│   ├── rental.sql           # Database schema creation
│   └── data_insert.sql      # Sample data insertion
│
├── .gitignore              # Git ignore rules
├── requirements.txt        # Python dependencies
└── README.md              # README file
```

## 💡 Usage

### For Customers

1. **Browse Cars**
   - View all available luxury cars
   - Use filters to narrow down options
   - Search by keywords

2. **Rent a Car**
   - Select desired vehicle
   - Choose rental dates
   - Select payment method
   - Confirm booking

3. **Manage Rentals**
   - View current rentals
   - Extend rental period
   - Check rental history
   - Process payments

4. **Account Management**
   - Update profile information
   - View order history
   - Manage documents

## 🔒 Security Features

### Password Security
- **SHA-256 hashing** for all passwords
- No plain text password storage
- Secure password validation rules

### Input Validation
- Email format verification
- Phone number validation
- PESEL number validation (Polish national ID)
- Document number verification

### Database Security
- Parameterized queries to prevent SQL injection
- Connection pooling with proper cleanup
- Environment variables for sensitive credentials
- Automatic connection management

### Session Management
- Secure user session handling
- Role-based access control
- Automatic logout on session timeout

### Dynamic Filtering
The application supports dynamic filtering with multiple criteria that can be combined for precise car selection.

### Rental Management
Comprehensive queries for creating rentals, tracking status, and managing extensions.