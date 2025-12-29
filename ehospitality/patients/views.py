from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import PatientProfile
from doctors.models import Prescription


# Create your views here.


@login_required
def patient_dashboard(request):
    return render(request, 'patients/dashboard.html')


@login_required
def patient_profile(request):
    profile = PatientProfile.objects.get(user=request.user)

    if request.method == "POST":
        profile.age = request.POST.get('age') or None
        profile.gender = request.POST.get('gender', '')
        profile.address = request.POST.get('address', '')
        profile.medical_history = request.POST.get('medical_history', '')
        profile.save()
        messages.success(request, "Profile updated successfully")
        return redirect('patient_dashboard')

    return render(request, 'patients/profile.html', {'profile': profile})

@login_required
def patient_prescriptions(request):
    patient = PatientProfile.objects.get(user=request.user)
    prescriptions = Prescription.objects.filter(appointment__patient=patient).order_by('-created_at')

    return render(request,'patients/prescriptions.html',{'prescriptions': prescriptions})

@login_required
def patient_medical_history(request):
    patient = PatientProfile.objects.get(user=request.user)
    prescriptions = Prescription.objects.filter(appointment__patient=patient).order_by('-created_at')

    return render(request,'patients/medical_history.html',{'patient': patient,'prescriptions': prescriptions})
