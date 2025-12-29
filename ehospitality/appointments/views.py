from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Appointment
from doctors.models import DoctorProfile
from patients.models import PatientProfile

# Create your views here.

@login_required
def book_appointment(request):
    patient = PatientProfile.objects.get(user=request.user)
    doctors = DoctorProfile.objects.all()
    if request.method == "POST":
        doctor_id = request.POST['doctor']
        date = request.POST['date']
        time = request.POST['time']
        Appointment.objects.create(patient=patient,doctor_id=doctor_id,date=date,time=time)
        return redirect('my_appointments')

    return render(request, 'patients/book.html', {'doctors': doctors})


@login_required
def my_appointments(request):
    patient = PatientProfile.objects.get(user=request.user)
    appointments = Appointment.objects.filter(patient=patient)
    return render(request, 'patients/my_appointments.html', {'appointments': appointments})


@login_required
def cancel_appointment(request, id):
    appointment = get_object_or_404(Appointment, id=id)
    appointment.status = "Cancelled"
    appointment.save()
    return redirect('my_appointments')


