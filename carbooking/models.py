from django.db import models
from django.contrib.auth.models import User


class Category(models.Model):
    name = models.TextField("Название категории")
    description = models.TextField("Описание категории")

    class Meta:
        verbose_name = "Категория"
        verbose_name_plural = "Категории"

    def __str__(self):
        return self.name



class Car(models.Model):
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    brand = models.TextField("Марка автомобиля")
    model = models.TextField("Модель автомобиля")
    number_plate = models.TextField("Номерной знак")
    year = models.IntegerField()
    picture = models.ImageField(upload_to='car_pictures/', null=True,)
    is_available = models.BooleanField(default=True)

    class Meta:
        verbose_name = "Автомобиль"
        verbose_name_plural = "Автомобили"
    def __str__(self):
        return f"{self.brand} {self.model} ({self.number_plate})"


class Booking(models.Model):
    STATUS_CHOICES = [
        ("active", "Active"),
        ("completed", "Completed"),
        ("canceled", "Canceled"),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE)
    car = models.ForeignKey(Car, on_delete=models.CASCADE)
    car_image=models.ImageField(upload_to='booking_car_images/', null=True)
    start_date = models.DateTimeField()
    end_date = models.DateTimeField()
    status = models.TextField(max_length=10, choices=STATUS_CHOICES, default="active")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Бронирование"
        verbose_name_plural = "Бронирования"

    def __str__(self):
        return f"Booking {self.id} - {self.car}"


class Payment(models.Model):
    booking = models.ForeignKey(Booking, on_delete=models.CASCADE)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    paid_at = models.DateTimeField(auto_now_add=True)
    payment_method = models.CharField(max_length=50)

    class Meta:
        verbose_name = "Платеж"
        verbose_name_plural = "Платежи"

    def __str__(self):
        return f"Payment for booking {self.booking.id}"
