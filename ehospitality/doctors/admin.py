from django.contrib import admin
from .models import DoctorProfile, Prescription

# Register your models here.

admin.site.register(DoctorProfile)
admin.site.register(Prescription)
