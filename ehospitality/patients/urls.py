from django.urls import path
from .views import *

urlpatterns = [
    path('dashboard/', patient_dashboard, name='patient_dashboard'),
    path('profile/', patient_profile, name='patient_profile'),
    path('prescriptions/', patient_prescriptions, name='patient_prescriptions'),
    path('medical-history/',patient_medical_history,name='patient_medical_history'),

]
