from django.contrib import admin
from django.urls import path
from django.views.generic import TemplateView
from . import views

urlpatterns = [

    # ===========================
    # Home Page
    # ===========================
    path("", TemplateView.as_view(template_name="index.html"), name="home"),

    # ===========================
    # Django Admin
    # ===========================
    path("admin/", admin.site.urls),

    # ===========================
    # Authentication
    # ===========================
    path("api/login/", views.login_view, name="login"),

    # ===========================
    # Customer URLs
    # ===========================
    path("customers/", views.customer_list, name="customer_list"),
    path("customers/add/", views.customer_add, name="customer_add"),
    path("customers/update/<int:pk>/", views.customer_update, name="customer_update"),
    path("customers/delete/<int:pk>/", views.customer_delete, name="customer_delete"),

    # ===========================
    # Driver URLs
    # ===========================
    path("drivers/", views.driver_list, name="driver_list"),
    path("drivers/add/", views.driver_add, name="driver_add"),
    path("drivers/update/<int:pk>/", views.driver_update, name="driver_update"),
    path("drivers/delete/<int:pk>/", views.driver_delete, name="driver_delete"),

    # ===========================
    # Vehicle URLs
    # ===========================
    path("vehicles/", views.vehicle_list, name="vehicle_list"),
    path("vehicles/add/", views.vehicle_add, name="vehicle_add"),
    path("vehicles/update/<int:pk>/", views.vehicle_update, name="vehicle_update"),
    path("vehicles/delete/<int:pk>/", views.vehicle_delete, name="vehicle_delete"),

    # ===========================
    # Booking URLs
    # ===========================
    path("bookings/", views.booking_list, name="booking_list"),
    path("bookings/add/", views.booking_add, name="booking_add"),
    path("bookings/update/<int:pk>/", views.booking_update, name="booking_update"),
    path("bookings/delete/<int:pk>/", views.booking_delete, name="booking_delete"),

    # ===========================
    # Payment URLs
    # ===========================
    path("payments/", views.payment_list, name="payment_list"),
    path("payments/add/", views.payment_add, name="payment_add"),
    path("payments/update/<int:pk>/", views.payment_update, name="payment_update"),
    path("payments/delete/<int:pk>/", views.payment_delete, name="payment_delete"),

    # ===========================
    # Frontend Pages
    # ===========================
    path("index.html", TemplateView.as_view(template_name="index.html")),
    path("login.html", TemplateView.as_view(template_name="login.html")),
    path("register.html", TemplateView.as_view(template_name="register.html")),
    path("customer_dashboard.html", TemplateView.as_view(template_name="customer_dashboard.html")),
    path("driver_dashboard.html", TemplateView.as_view(template_name="driver_dashboard.html")),
    path("vehicles.html", TemplateView.as_view(template_name="vehicles.html")),
    path("booking.html", TemplateView.as_view(template_name="booking.html")),
    path("payment.html", TemplateView.as_view(template_name="payment.html")),
    path("booking_history.html", TemplateView.as_view(template_name="booking_history.html")),
]