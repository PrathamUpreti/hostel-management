from django.urls import path
from .views import home, login_view, register_view

urlpatterns = [
    path('', home),
    path('login', login_view),
    path('register', register_view),
]