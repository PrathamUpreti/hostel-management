from django.contrib import admin
from django.urls import path, include
from fees.views import receipt

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('users.urls')),
    path('rooms/', include('rooms.urls')),
    path('complaint/', include('complaints.urls')),
    path('fees/', include('fees.urls')),
    path('receipt/', receipt),
]