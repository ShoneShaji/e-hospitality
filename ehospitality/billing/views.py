from django.shortcuts import render
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import Bill
from appointments.models import Appointment

# Create your views here.

@login_required
def generate_bill(request, id):
    appointment = Appointment.objects.get(id=id)
    Bill.objects.create(appointment=appointment, amount=500)
    return redirect('view_bills')

@login_required
def view_bills(request):
    bills = Bill.objects.filter(appointment__patient__user=request.user)
    return render(request, 'patients/bills.html', {'bills': bills})

@login_required
def pay_bill(request, id):
    bill = Bill.objects.get(id=id)
    bill.paid = True
    bill.save()
    return redirect('view_bills')





