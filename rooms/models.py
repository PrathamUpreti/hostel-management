from django.db import models
from users.models import Student

class Room(models.Model):
    room_number = models.CharField(max_length=10)
    capacity = models.IntegerField()
    available_beds = models.IntegerField()

class Allocation(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    room = models.ForeignKey(Room, on_delete=models.CASCADE)