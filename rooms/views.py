from django.shortcuts import render, redirect
from .models import Room, Allocation
from users.models import Student
from django.http import HttpResponse


def room_list(request):   # ✅ NAME MUST BE EXACT
    rooms = Room.objects.all()
    return render(request, 'rooms.html', {'rooms': rooms})


def allocate_room(request, room_id):
    try:
        student = Student.objects.get(user=request.user)
    except:
        return HttpResponse("⚠️ Create Student in Admin first")

    room = Room.objects.get(id=room_id)

    if Allocation.objects.filter(student=student).exists():
        return HttpResponse("⚠️ You already booked a room")

    if room.available_beds > 0:
        Allocation.objects.create(student=student, room=room)
        room.available_beds -= 1
        room.save()

        return render(request, 'booking_success.html', {'room': room})

    return HttpResponse("❌ No beds available")