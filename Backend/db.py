from django.db import models

class Customer(models.Model):
    customer_id = models.IntegerField(primary_key=True)
    full_name = models.CharField(max_length=255)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=20)
    address = models.TextField()
    password = models.CharField(max_length=255)

    def save(self, *args, **kwargs):
        if not self.customer_id:
            max_id = Customer.objects.aggregate(models.Max('customer_id'))['customer_id__max']
            self.customer_id = (max_id + 1) if max_id else 101
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.customer_id} - {self.full_name}"


class Driver(models.Model):
    AVAILABILITY_CHOICES = [
        ('Available', 'Available'),
        ('Busy', 'Busy'),
        ('Offline', 'Offline'),
    ]
    driver_id = models.IntegerField(primary_key=True)
    driver_name = models.CharField(max_length=255)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=20)
    license_number = models.CharField(max_length=50)
    experience = models.IntegerField()
    availability = models.CharField(max_length=20, choices=AVAILABILITY_CHOICES, default='Available')
    password = models.CharField(max_length=255, default='driver123') # Extra field for login authentication

    def save(self, *args, **kwargs):
        if not self.driver_id:
            max_id = Driver.objects.aggregate(models.Max('driver_id'))['driver_id__max']
            self.driver_id = (max_id + 1) if max_id else 201
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.driver_id} - {self.driver_name} ({self.availability})"


class Vehicle(models.Model):
    VEHICLE_TYPE_CHOICES = [
        ('Sedan', 'Sedan'),
        ('Hatchback', 'Hatchback'),
        ('SUV', 'SUV'),
        ('Auto', 'Auto'),
        ('Bike', 'Bike'),
        ('Luxury', 'Luxury'),
    ]
    vehicle_id = models.IntegerField(primary_key=True)
    driver_name = models.CharField(max_length=255)
    vehicle_type = models.CharField(max_length=20, choices=VEHICLE_TYPE_CHOICES)
    vehicle_number = models.CharField(max_length=50)
    seating_capacity = models.IntegerField()
    model = models.CharField(max_length=255)

    def save(self, *args, **kwargs):
        if not self.vehicle_id:
            max_id = Vehicle.objects.aggregate(models.Max('vehicle_id'))['vehicle_id__max']
            self.vehicle_id = (max_id + 1) if max_id else 301
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.vehicle_id} - {self.model} ({self.vehicle_number})"


class Booking(models.Model):
    RIDE_STATUS_CHOICES = [
        ('Requested', 'Requested'),
        ('Accepted', 'Accepted'),
        ('In Progress', 'In Progress'),
        ('Completed', 'Completed'),
        ('Cancelled', 'Cancelled'),
    ]
    booking_id = models.IntegerField(primary_key=True)
    customer_name = models.CharField(max_length=255)
    driver_name = models.CharField(max_length=255, blank=True, null=True)
    pickup_location = models.CharField(max_length=255)
    drop_location = models.CharField(max_length=255)
    booking_date = models.DateField()
    fare = models.IntegerField()
    ride_status = models.CharField(max_length=20, choices=RIDE_STATUS_CHOICES, default='Requested')

    def save(self, *args, **kwargs):
        if not self.booking_id:
            max_id = Booking.objects.aggregate(models.Max('booking_id'))['booking_id__max']
            self.booking_id = (max_id + 1) if max_id else 401
        super().save(*args, **kwargs)

    def __str__(self):
        return f"Booking {self.booking_id} - Customer: {self.customer_name}, Status: {self.ride_status}"


class Payment(models.Model):
    PAYMENT_METHOD_CHOICES = [
        ('UPI', 'UPI'),
        ('Credit Card', 'Credit Card'),
        ('Debit Card', 'Debit Card'),
        ('Wallet', 'Wallet'),
        ('Cash', 'Cash'),
    ]
    PAYMENT_STATUS_CHOICES = [
        ('Success', 'Success'),
        ('Pending', 'Pending'),
        ('Failed', 'Failed'),
    ]
    payment_id = models.IntegerField(primary_key=True)
    booking_id = models.IntegerField()
    customer_name = models.CharField(max_length=255)
    amount = models.IntegerField()
    payment_method = models.CharField(max_length=20, choices=PAYMENT_METHOD_CHOICES)
    payment_status = models.CharField(max_length=20, choices=PAYMENT_STATUS_CHOICES, default='Pending')
    transaction_id = models.CharField(max_length=100)
    payment_date = models.DateField()

    def save(self, *args, **kwargs):
        if not self.payment_id:
            max_id = Payment.objects.aggregate(models.Max('payment_id'))['payment_id__max']
            self.payment_id = (max_id + 1) if max_id else 501
        super().save(*args, **kwargs)

    def __str__(self):
        return f"Payment {self.payment_id} - Booking {self.booking_id}, Amount: {self.amount}"
