from django.urls import path
from .views import pay_fee, receipt

urlpatterns = [
    path('', pay_fee),
    path('receipt/', receipt),
]