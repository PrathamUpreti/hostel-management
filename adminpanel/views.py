from django.shortcuts import render
from fees.models import Fee
from complaints.models import Complaint
from rooms.models import Room

def dashboard(request):
    return render(request, 'dashboard.html', {
        'fees': Fee.objects.count(),
        'complaints': Complaint.objects.count(),
        'rooms': Room.objects.count(),
    })