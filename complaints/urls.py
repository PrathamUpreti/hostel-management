from django.urls import path
from .views import complaint_view

urlpatterns = [
    path('', complaint_view),
]