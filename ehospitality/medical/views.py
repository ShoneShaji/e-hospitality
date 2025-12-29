from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import MedicalRecord
from patients.models import PatientProfile
from doctors.models import DoctorProfile
from django.contrib import messages

# Create your views here.

@login_required
def add_medical_record(request, patient_id):
    patient = PatientProfile.objects.get(id=patient_id)
    doctor = DoctorProfile.objects.get(user=request.user)

    if request.method == "POST":
        diagnosis = request.POST.get('diagnosis')
        medications = request.POST.get('medications')
        allergies = request.POST.get('allergies')
        notes = request.POST.get('treatment_notes')

        MedicalRecord.objects.create(patient=patient,doctor=doctor,diagnosis=diagnosis,medications=medications,allergies=allergies,treatment_notes=notes)
        messages.success(request, "Medical record added successfully")
        return redirect('doctor_appointments')

    return render(request, 'medical/add_record.html', {'patient': patient})

@login_required
def patient_medical_history(request):
    patient = PatientProfile.objects.get(user=request.user)
    records = MedicalRecord.objects.filter(patient=patient).order_by('-created_at')

    return render(request, 'medical/patient_history.html', {'records': records})


