import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'Backend.settings')
django.setup()

from Backend.db import Customer, Driver, Vehicle, Booking, Payment

print("Seeding database with sample testing data...")

# Seed Customer
customer, created = Customer.objects.update_or_create(
    customer_id=101,
    defaults={
        'full_name': 'Rahul Sharma',
        'email': 'rahul@gmail.com',
        'phone': '9876543210',
        'address': 'Hyderabad',
        'password': 'rahul123'
    }
)
print(f"Customer 101: {'Created' if created else 'Updated'}")

# Seed Driver
driver, created = Driver.objects.update_or_create(
    driver_id=201,
    defaults={
        'driver_name': 'Ramesh Kumar',
        'email': 'ramesh@gmail.com',
        'phone': '9988776655',
        'license_number': 'DL123456789',
        'experience': 5,
        'availability': 'Available',
        'password': 'driver123'
    }
)
print(f"Driver 201: {'Created' if created else 'Updated'}")

# Seed Vehicle
vehicle, created = Vehicle.objects.update_or_create(
    vehicle_id=301,
    defaults={
        'driver_name': 'Ramesh Kumar',
        'vehicle_type': 'Sedan',
        'vehicle_number': 'TS09AB1234',
        'seating_capacity': 4,
        'model': 'Hyundai Verna'
    }
)
print(f"Vehicle 301: {'Created' if created else 'Updated'}")

# Seed Booking
booking, created = Booking.objects.update_or_create(
    booking_id=401,
    defaults={
        'customer_name': 'Rahul Sharma',
        'driver_name': 'Ramesh Kumar',
        'pickup_location': 'Madhapur',
        'drop_location': 'Gachibowli',
        'booking_date': '2026-08-15',
        'fare': 350,
        'ride_status': 'Accepted'
    }
)
print(f"Booking 401: {'Created' if created else 'Updated'}")

# Seed Payment
payment, created = Payment.objects.update_or_create(
    payment_id=501,
    defaults={
        'booking_id': 401,
        'customer_name': 'Rahul Sharma',
        'amount': 350,
        'payment_method': 'UPI',
        'payment_status': 'Success',
        'transaction_id': 'TXN456789123',
        'payment_date': '2026-08-15'
    }
)
print(f"Payment 501: {'Created' if created else 'Updated'}")

print("Seeding complete successfully!")
