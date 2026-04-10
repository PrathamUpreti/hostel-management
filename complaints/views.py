from django.shortcuts import render, redirect
from .models import Complaint
from users.models import Student

def complaint_view(request):
    student = Student.objects.get(user=request.user)

    if request.method == 'POST':
        Complaint.objects.create(
            student=student,
            issue=request.POST['issue']
        )
        return redirect('/rooms')

    return render(request, 'complaint.html')