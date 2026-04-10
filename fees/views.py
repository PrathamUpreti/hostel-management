from django.shortcuts import render, redirect
from django.http import HttpResponse
from .models import Fee
from users.models import Student
from reportlab.platypus import SimpleDocTemplate, Paragraph
from reportlab.lib.styles import getSampleStyleSheet


def pay_fee(request):
    try:
        student = Student.objects.get(user=request.user)
    except:
        return HttpResponse("Create Student in Admin first")

    if request.method == 'POST':
        Fee.objects.create(
            student=student,
            amount=5000,
            status='Paid'
        )
        return redirect('/receipt')

    return render(request, 'pay_fee.html')


def receipt(request):
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename=\"receipt.pdf\"'

    doc = SimpleDocTemplate(response)
    styles = getSampleStyleSheet()

    elements = []
    elements.append(Paragraph("Hostel Fee Receipt", styles['Title']))
    elements.append(Paragraph(f"Student: {request.user.username}", styles['Normal']))
    elements.append(Paragraph("Amount: ₹5000", styles['Normal']))

    doc.build(elements)

    return response