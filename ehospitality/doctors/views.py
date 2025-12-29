from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from appointments.models import Appointment
from .models import Prescription, DoctorProfile
from billing.models import Bill
from patients.models import PatientProfile


@login_required
def doctor_dashboard(request):
    profile = DoctorProfile.objects.get(user=request.user)
    return render(request, 'doctors/dashboard.html', {'profile': profile})


@login_required
def doctor_profile(request):
    profile = DoctorProfile.objects.get(user=request.user)

    if request.method == "POST":
        profile.specialization = request.POST.get('specialization')
        profile.experience = request.POST.get('experience')
        available_from = request.POST.get('available_from')
        available_to = request.POST.get('available_to')

        if available_from and available_to:
            if available_from >= available_to:
                messages.error(request,"Available From time must be earlier than Available To time")
                return redirect('doctor_profile')

            profile.available_from = available_from
            profile.available_to = available_to
        else:
            profile.available_from = None
            profile.available_to = None

        profile.save()
        messages.success(request, "Profile updated successfully")
        return redirect('doctor_dashboard')

    return render(request, 'doctors/profile.html', {'profile': profile})


@login_required
def doctor_appointments(request):
    appointments = Appointment.objects.filter(doctor__user=request.user)
    return render(request, 'doctors/appointments.html', {'appointments': appointments})


@login_required
def prescribe(request, id):
    appointment = Appointment.objects.get(id=id)

    if request.method == "POST":
        medicines = request.POST.get('medicines')
        instructions = request.POST.get('instructions')

        interaction_pairs = [
            ("aspirin", "warfarin"),
            ("ibuprofen", "diclofenac"),
            ("ibuprofen", "naproxen"),
            ("warfarin", "heparin"),
            ("paracetamol", "alcohol"),
            ("ciprofloxacin", "theophylline"),
            ("erythromycin", "simvastatin"),
            ("amoxicillin", "methotrexate"),
            ("clopidogrel", "omeprazole"),
            ("metformin", "contrast"),
        ]

        meds = [m.strip().lower() for m in medicines.split(",")]
        warning = ""

        for drug1, drug2 in interaction_pairs:
            if drug1 in meds and drug2 in meds:
                warning = (f"Warning: {drug1.title()} and {drug2.title()}"f"should not be taken together")
                break

        Prescription.objects.create(appointment=appointment,medicines=medicines,instructions=instructions)

        appointment.status = "Completed"
        Bill.objects.get_or_create(appointment=appointment,defaults={'amount': 500})
        appointment.save()
        if warning:
            messages.warning(request, warning)
        else:
            messages.success(request, "Prescription added successfully")

        return redirect('doctor_appointments')

    return render(request, 'doctors/prescribe.html', {'appointment': appointment})

@login_required
def send_to_pharmacy(request, prescription_id):
    prescription = Prescription.objects.get(id=prescription_id)
    prescription.sent_to_pharmacy = True
    prescription.save()
    messages.success(request, "Prescription sent to pharmacy")
    return redirect('doctor_appointments')


@login_required
def patient_details(request, appointment_id):
    appointment = Appointment.objects.get(id=appointment_id)
    patient = appointment.patient
    prescriptions = Prescription.objects.filter(appointment__patient=patient).order_by('-created_at')
    return render(request, 'doctors/patient_details.html',{'patient': patient,'appointment': appointment,'prescriptions': prescriptions})





