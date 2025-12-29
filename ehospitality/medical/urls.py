from django.urls import path
from .views import *

urlpatterns = [
    path('add/<int:patient_id>/', add_medical_record, name='add_medical_record'),
    path('history/', patient_medical_history, name='patient_medical_history'),
]
