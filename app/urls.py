from django.contrib import admin
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from carbooking.api import CategoryViewSet, CarViewSet, BookingViewSet, PaymentViewSet

router = DefaultRouter()
router.register(r'categories', CategoryViewSet)
router.register(r'cars', CarViewSet)
router.register(r'bookings', BookingViewSet)
router.register(r'payments', PaymentViewSet)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include(router.urls)),
]
