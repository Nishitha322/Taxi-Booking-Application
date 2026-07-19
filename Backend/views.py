from rest_framework import serializers, status
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .db import Customer, Driver, Vehicle, Booking, Payment

# ================= Serializers =================

class CustomerSerializer(serializers.ModelSerializer):
    customer_id = serializers.IntegerField(required=False)
    class Meta:
        model = Customer
        fields = '__all__'


class DriverSerializer(serializers.ModelSerializer):
    driver_id = serializers.IntegerField(required=False)
    class Meta:
        model = Driver
        fields = '__all__'


class VehicleSerializer(serializers.ModelSerializer):
    vehicle_id = serializers.IntegerField(required=False)
    class Meta:
        model = Vehicle
        fields = '__all__'


class BookingSerializer(serializers.ModelSerializer):
    booking_id = serializers.IntegerField(required=False)
    class Meta:
        model = Booking
        fields = '__all__'


class PaymentSerializer(serializers.ModelSerializer):
    payment_id = serializers.IntegerField(required=False)
    class Meta:
        model = Payment
        fields = '__all__'

# ================= Login View =================

@api_view(['POST'])
def login_view(request):
    email = request.data.get('email')
    password = request.data.get('password')
    role = request.data.get('role')

    if not email or not password or not role:
        return Response({"error": "Email, password, and role are required"}, status=status.HTTP_400_BAD_REQUEST)

    if role == 'admin':
        if email == 'admin@taxi.com' and password == 'admin123':
            return Response({
                "message": "Login successful",
                "user": {"email": email, "full_name": "Administrator"},
                "role": "admin"
            }, status=status.HTTP_200_OK)
        return Response({"error": "Invalid admin credentials"}, status=status.HTTP_400_BAD_REQUEST)

    elif role == 'driver':
        try:
            driver = Driver.objects.get(email=email)
            if driver.password == password:
                return Response({
                    "message": "Login successful",
                    "user": DriverSerializer(driver).data,
                    "role": "driver"
                }, status=status.HTTP_200_OK)
            return Response({"error": "Invalid driver password"}, status=status.HTTP_400_BAD_REQUEST)
        except Driver.DoesNotExist:
            return Response({"error": "Driver with this email does not exist"}, status=status.HTTP_400_BAD_REQUEST)

    elif role == 'customer':
        try:
            customer = Customer.objects.get(email=email)
            if customer.password == password:
                return Response({
                    "message": "Login successful",
                    "user": CustomerSerializer(customer).data,
                    "role": "customer"
                }, status=status.HTTP_200_OK)
            return Response({"error": "Invalid customer password"}, status=status.HTTP_400_BAD_REQUEST)
        except Customer.DoesNotExist:
            return Response({"error": "Customer with this email does not exist"}, status=status.HTTP_400_BAD_REQUEST)

    return Response({"error": "Invalid role specified"}, status=status.HTTP_400_BAD_REQUEST)

# ================= Customer CRUD =================

@api_view(['POST'])
def customer_add(request):
    serializer = CustomerSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET'])
def customer_list(request):
    customers = Customer.objects.all()
    serializer = CustomerSerializer(customers, many=True)
    return Response(serializer.data, status=status.HTTP_200_OK)


@api_view(['PUT', 'POST'])  # Accept POST or PUT for updates to make testing flexible
def customer_update(request, pk):
    try:
        customer = Customer.objects.get(pk=pk)
    except Customer.DoesNotExist:
        return Response({"error": "Customer not found"}, status=status.HTTP_404_NOT_FOUND)
    
    serializer = CustomerSerializer(customer, data=request.data, partial=True)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_200_OK)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['DELETE', 'POST', 'GET']) # Accept other methods for delete to make it robust
def customer_delete(request, pk):
    try:
        customer = Customer.objects.get(pk=pk)
    except Customer.DoesNotExist:
        return Response({"error": "Customer not found"}, status=status.HTTP_404_NOT_FOUND)
    
    customer.delete()
    return Response({"message": "Customer deleted successfully"}, status=status.HTTP_200_OK)

# ================= Driver CRUD =================

@api_view(['POST'])
def driver_add(request):
    serializer = DriverSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET'])
def driver_list(request):
    drivers = Driver.objects.all()
    serializer = DriverSerializer(drivers, many=True)
    return Response(serializer.data, status=status.HTTP_200_OK)


@api_view(['PUT', 'POST'])
def driver_update(request, pk):
    try:
        driver = Driver.objects.get(pk=pk)
    except Driver.DoesNotExist:
        return Response({"error": "Driver not found"}, status=status.HTTP_404_NOT_FOUND)
    
    serializer = DriverSerializer(driver, data=request.data, partial=True)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_200_OK)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['DELETE', 'POST', 'GET'])
def driver_delete(request, pk):
    try:
        driver = Driver.objects.get(pk=pk)
    except Driver.DoesNotExist:
        return Response({"error": "Driver not found"}, status=status.HTTP_404_NOT_FOUND)
    
    driver.delete()
    return Response({"message": "Driver deleted successfully"}, status=status.HTTP_200_OK)

# ================= Vehicle CRUD =================

@api_view(['POST'])
def vehicle_add(request):
    serializer = VehicleSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET'])
def vehicle_list(request):
    vehicles = Vehicle.objects.all()
    serializer = VehicleSerializer(vehicles, many=True)
    return Response(serializer.data, status=status.HTTP_200_OK)


@api_view(['PUT', 'POST'])
def vehicle_update(request, pk):
    try:
        vehicle = Vehicle.objects.get(pk=pk)
    except Vehicle.DoesNotExist:
        return Response({"error": "Vehicle not found"}, status=status.HTTP_404_NOT_FOUND)
    
    serializer = VehicleSerializer(vehicle, data=request.data, partial=True)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_200_OK)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['DELETE', 'POST', 'GET'])
def vehicle_delete(request, pk):
    try:
        vehicle = Vehicle.objects.get(pk=pk)
    except Vehicle.DoesNotExist:
        return Response({"error": "Vehicle not found"}, status=status.HTTP_404_NOT_FOUND)
    
    vehicle.delete()
    return Response({"message": "Vehicle deleted successfully"}, status=status.HTTP_200_OK)

# ================= Ride Booking CRUD =================

@api_view(['POST'])
def booking_add(request):
    serializer = BookingSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET'])
def booking_list(request):
    bookings = Booking.objects.all()
    serializer = BookingSerializer(bookings, many=True)
    return Response(serializer.data, status=status.HTTP_200_OK)


@api_view(['PUT', 'POST'])
def booking_update(request, pk):
    try:
        booking = Booking.objects.get(pk=pk)
    except Booking.DoesNotExist:
        return Response({"error": "Booking not found"}, status=status.HTTP_404_NOT_FOUND)
    
    serializer = BookingSerializer(booking, data=request.data, partial=True)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_200_OK)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['DELETE', 'POST', 'GET'])
def booking_delete(request, pk):
    try:
        booking = Booking.objects.get(pk=pk)
    except Booking.DoesNotExist:
        return Response({"error": "Booking not found"}, status=status.HTTP_404_NOT_FOUND)
    
    booking.delete()
    return Response({"message": "Booking deleted successfully"}, status=status.HTTP_200_OK)

# ================= Payment CRUD =================

@api_view(['POST'])
def payment_add(request):
    serializer = PaymentSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET'])
def payment_list(request):
    payments = Payment.objects.all()
    serializer = PaymentSerializer(payments, many=True)
    return Response(serializer.data, status=status.HTTP_200_OK)


@api_view(['PUT', 'POST'])
def payment_update(request, pk):
    try:
        payment = Payment.objects.get(pk=pk)
    except Payment.DoesNotExist:
        return Response({"error": "Payment not found"}, status=status.HTTP_404_NOT_FOUND)
    
    serializer = PaymentSerializer(payment, data=request.data, partial=True)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_200_OK)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['DELETE', 'POST', 'GET'])
def payment_delete(request, pk):
    try:
        payment = Payment.objects.get(pk=pk)
    except Payment.DoesNotExist:
        return Response({"error": "Payment not found"}, status=status.HTTP_404_NOT_FOUND)
    
    payment.delete()
    return Response({"message": "Payment deleted successfully"}, status=status.HTTP_200_OK)
