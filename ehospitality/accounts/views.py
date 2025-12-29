from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth import authenticate, login, logout
from .models import User
from patients.models import PatientProfile
from doctors.models import DoctorProfile
from appointments.models import Appointment
from facility.models import *
from django.contrib import messages

# Create your views here.

def register(request):
    if request.method == "POST":
        username = request.POST.get('username')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        gender = request.POST.get('gender', '')
        password = request.POST.get('password')
        confirm = request.POST.get('confirm_password')
        role = request.POST.get('role')

        if not email:
            messages.error(request, "Email is required")
            return redirect('register')
        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists")
            return redirect('register')
        if User.objects.filter(email=email).exists():
            messages.error(request, "Email already exists")
            return redirect('register')
        if password != confirm:
            messages.error(request, "Passwords do not match")
            return redirect('register')

        user = User.objects.create_user(username=username,email=email,phone=phone,password=password,role=role)

        if role == "patient":
            PatientProfile.objects.create(user=user,age=request.POST.get('age', 0),gender=gender,address=request.POST.get('address', ''))
        elif role == "doctor":
            DoctorProfile.objects.create(user=user,specialization=request.POST.get('specialization', ''),experience=request.POST.get('experience', 0))

        messages.success(request, "Registration successful")
        return redirect('login')

    return render(request, "accounts/register.html")

def login_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            if user.is_superuser:
                return redirect("admin_dashboard")
            if user.role == "doctor":
                return redirect("doctor_dashboard")
            if user.role == "patient":
                return redirect("patient_dashboard")

            messages.error(request, "Invalid user role")
            logout(request)
            return redirect("login")

        else:
            messages.error(request, "Invalid username or password")

    return render(request, "accounts/login.html")


def forgot_password(request):
    if request.method == "POST":
        username = request.POST.get("username")
        new_password = request.POST.get("new_password")
        confirm_password = request.POST.get("confirm_password")

        if new_password != confirm_password:
            messages.error(request, "Passwords do not match")
            return redirect("accounts/forgot_password")

        try:
            user = User.objects.get(username=username)
            user.set_password(new_password)
            user.save()
            messages.success(request, "Password reset successful. Please login.")
            return redirect("login")
        except User.DoesNotExist:
            messages.error(request, "Username not found")

    return render(request, "accounts/forgot_password.html")

def logout_view(request):
    logout(request)
    messages.success(request, "Logged out successfully")
    return redirect('login')

@login_required
def admin_dashboard(request):
    if not request.user.is_superuser:
        return redirect('login')

    context = {
        'total_users': User.objects.count(),
        'total_doctors': DoctorProfile.objects.count(),
        'total_patients': PatientProfile.objects.count(),
        'total_appointments': Appointment.objects.count(),
    }
    return render(request, 'admin/dashboard.html', context)

@login_required
def admin_users(request):
    if not request.user.is_superuser:
        return redirect('login')

    users = User.objects.all()
    return render(request, 'admin/users.html', {'users': users})

@login_required
def admin_appointments(request):
    if not request.user.is_superuser:
        return redirect('login')

    appointments = Appointment.objects.all()
    return render(request,'admin/appointments.html',{'appointments': appointments})

@login_required
def admin_facility(request):
    if not request.user.is_superuser:
        return redirect('login')

    departments = Department.objects.all()
    resources = Resource.objects.all()

    return render(request,'admin/facility.html',{'departments': departments,'resources': resources})