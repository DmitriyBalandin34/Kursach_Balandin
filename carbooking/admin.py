from django.contrib import admin
from .models import Category, Car, Booking, Payment

admin.site.register(Category)
admin.site.register(Car)
admin.site.register(Booking)
admin.site.register(Payment)

class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'description')

class CarAdmin(admin.ModelAdmin):
    list_display = ('brand', 'model', 'number_plate', 'year', 'is_available', 'category')

class BookingAdmin(admin.ModelAdmin):
    list_display = ('user', 'car', 'start_date', 'end_date', 'status', 'created_at')

class PaymentAdmin(admin.ModelAdmin):
    list_display = ('booking', 'amount', 'paid_at', 'payment_method')

