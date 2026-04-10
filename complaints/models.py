from django.db import models
from users.models import Student

class Complaint(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    issue = models.TextField()
    status = models.CharField(max_length=20, default='Pending')