# Register the database models from db.py so Django migrations detect them
from .db import Customer, Driver, Vehicle, Booking, Payment
