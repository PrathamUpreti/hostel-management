from django.urls import path
from .views import room_list, allocate_room

urlpatterns = [
    path('', room_list),
    path('allocate/<int:room_id>/', allocate_room),
]