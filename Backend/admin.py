from django.contrib import admin
from .db import Customer, Driver, Vehicle, Booking, Payment

# Register your models here.
@admin.register(Customer)
class CustomerAdmin(admin.ModelAdmin):
    list_display = ('customer_id', 'full_name', 'email', 'phone', 'address')
    search_fields = ('full_name', 'email', 'phone')


@admin.register(Driver)
class DriverAdmin(admin.ModelAdmin):
    list_display = ('driver_id', 'driver_name', 'email', 'phone', 'license_number', 'experience', 'availability')
    list_filter = ('availability',)
    search_fields = ('driver_name', 'email', 'phone', 'license_number')


@admin.register(Vehicle)
class VehicleAdmin(admin.ModelAdmin):
    list_display = ('vehicle_id', 'driver_name', 'model', 'vehicle_type', 'vehicle_number', 'seating_capacity')
    list_filter = ('vehicle_type',)
    search_fields = ('driver_name', 'model', 'vehicle_number')


@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ('booking_id', 'customer_name', 'driver_name', 'pickup_location', 'drop_location', 'booking_date', 'fare', 'ride_status')
    list_filter = ('ride_status', 'booking_date')
    search_fields = ('customer_name', 'driver_name', 'pickup_location', 'drop_location')


@admin.register(Payment)
class PaymentAdmin(admin.ModelAdmin):
    list_display = ('payment_id', 'booking_id', 'customer_name', 'amount', 'payment_method', 'payment_status', 'transaction_id', 'payment_date')
    list_filter = ('payment_method', 'payment_status', 'payment_date')
    search_fields = ('customer_name', 'transaction_id', 'booking_id')
