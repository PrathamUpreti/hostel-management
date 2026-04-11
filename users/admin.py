from django.contrib import admin
from .models import Student

class StudentAdmin(admin.ModelAdmin):
    list_display = ['id', 'user']   # adjust fields

admin.site.register(Student, StudentAdmin)