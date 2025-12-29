from django.urls import path
from .views import *

urlpatterns = [
    path('dashboard/', doctor_dashboard, name='doctor_dashboard'),
    path('profile/', doctor_profile, name='doctor_profile'),
    path('appointments/', doctor_appointments, name='doctor_appointments'),
    path('prescribe/<int:id>/', prescribe, name='prescribe'),
    path('patient/<int:appointment_id>/',patient_details,name='doctor_patient_details'),
]
