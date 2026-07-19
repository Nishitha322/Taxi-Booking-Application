# CabGo - Taxi Booking Application

CabGo is a modern, responsive, and visually stunning web application for taxi booking, ride-sharing, and driver management. The system connects passengers with nearby available drivers for a seamless transportation experience.

Developed using **Django REST APIs** for the backend, **SQLite** for the database, and **HTML5/CSS3/JavaScript (Fetch API)** for the frontend.

---

## 🚀 Getting Started

### 📋 Prerequisites
Ensure you have the following installed on your machine:
- Python (v3.8 or higher)
- Django and Django REST Framework (`pip install django djangorestframework django-cors-headers`)

### 🛠️ Backend Setup & Startup
1. **Initialize Migrations & Create Database:**
   Generate the SQLite schema based on the Django ORM models:
   ```bash
   python manage.py makemigrations Backend
   python manage.py migrate
   ```
2. **Seed the Database with Sample Testing Data:**
   Run the pre-configured seed script to insert sample customers, drivers, vehicles, and booking history:
   ```bash
   python seed_db.py
   ```
3. **Start the Development Server:**
   Launch the Django server:
   ```bash
   python manage.py runserver
   ```
   The backend will start and run on `http://127.0.0.1:8000/`.

---

### 🌐 Frontend Setup
The frontend works out-of-the-box and connects to the backend over the Fetch API (via CORS).
1. Open the [Frontend/index.html](file:///c:/Users/Jagadeesh/OneDrive/Desktop/PFSD%20projects/taxi%20booking%20application/Frontend/index.html) file directly in any modern browser (or serve it using Live Server or any static web host).
2. Enjoy the dark-themed design system, smooth glassmorphism, responsive cards, and dynamic state updates.

---

## 🔒 Sample Test Credentials

To ease grading and manual verification, the database is pre-seeded with the following roles:

| Role | Email / ID | Password | Notes |
| :--- | :--- | :--- | :--- |
| **Customer** | `rahul@gmail.com` | `rahul123` | Pre-seeded with ₹350 ride history and a active trip. |
| **Driver** | `ramesh@gmail.com` | `driver123` | Pre-seeded with a Sedan vehicle and rating of 4.9. |
| **Admin** | `admin@taxi.com` | `admin123` | Central command credentials. Has full CRUD power. |

---

## 📁 Project Folder Structure

```text
TaxiBookingApplication/
│
├── Backend/
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   ├── views.py
│   ├── db.py             # Database Schema Definitions
│   ├── models.py         # Registered Django Models
│   ├── wsgi.py
│   └── asgi.py
│
├── Frontend/
│   ├── index.html        # Home / Landing Page
│   ├── login.html        # Unified Auth Login
│   ├── register.html     # Customer/Driver Sign Up
│   ├── booking.html      # Ride Booking Terminal
│   ├── drivers.html      # Driver Profile Details
│   ├── payments.html     # Checkout Payment Terminal
│   ├── ride_history.html # Customer Journey Logs
│   ├── customer_dashboard.html # Customer Interface & Ride Tracker
│   ├── driver_dashboard.html   # Driver Control Center
│   ├── admin_dashboard.html    # Full Admin CRUD Operations
│   ├── style.css         # Responsive Dark Theme Styles
│   └── script.js         # Fetch requests and state managers
│
├── db.sqlite3            # SQLite Database File
├── manage.py             # Django Manager script
├── seed_db.py            # Database populating script
├── test_apis.py          # Automated API test suite
└── README.md             # Project documentation
```

---

## 📡 REST API Endpoint Specifications

The application exposes **20 CRUD endpoints** for database modules, plus a unified login API. All views return standardized JSON structures.

### 🔐 Authentication Helper
- `POST` `/api/login/` - Validate login parameters (email, password, role) and return user profile details.

### 👥 Customer Management
- `POST` `/customers/add/` - Create a new customer profile.
- `GET` `/customers/` - Get all registered customers.
- `PUT` `/customers/update/<id>/` - Update fields of customer `#id`.
- `DELETE` `/customers/delete/<id>/` - Remove customer `#id` from the database.

### 🚕 Driver Management
- `POST` `/drivers/add/` - Create a new driver profile.
- `GET` `/drivers/` - Get all drivers.
- `PUT` `/drivers/update/<id>/` - Update driver fields / availability status.
- `DELETE` `/drivers/delete/<id>/` - Remove driver `#id` from database.

### 🚘 Vehicle Management
- `POST` `/vehicles/add/` - Add a new vehicle and link it to a driver name.
- `GET` `/vehicles/` - Get all vehicles.
- `PUT` `/vehicles/update/<id>/` - Update vehicle parameters.
- `DELETE` `/vehicles/delete/<id>/` - Remove vehicle `#id` from database.

### 📅 Ride Booking Management
- `POST` `/bookings/add/` - Initiate a booking request (Requested state).
- `GET` `/bookings/` - Get all bookings.
- `PUT` `/bookings/update/<id>/` - Update booking status / driver assignment.
- `DELETE` `/bookings/delete/<id>/` - Remove booking `#id`.

### 💳 Payment Management
- `POST` `/payments/add/` - Create transaction records and log fares.
- `GET` `/payments/` - Get all payment histories.
- `PUT` `/payments/update/<id>/` - Update payment records.
- `DELETE` `/payments/delete/<id>/` - Remove payment log `#id`.

---

## 🧪 Automated Testing
Run the included test script `test_apis.py` to automatically assert all CRUD functions work as expected:
```bash
python test_apis.py
```
This script makes requests directly to the Django server to create, list, edit, and delete instances, confirming status codes (201 Created, 200 OK) for all 20 APIs.
