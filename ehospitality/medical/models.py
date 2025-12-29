from django.db import models
from patients.models import PatientProfile
from doctors.models import DoctorProfile

# Create your models here.

class MedicalRecord(models.Model):
    patient = models.ForeignKey(PatientProfile, on_delete=models.CASCADE)
    doctor = models.ForeignKey(DoctorProfile, on_delete=models.SET_NULL, null=True)
    diagnosis = models.CharField(max_length=255)
    medications = models.TextField()
    allergies = models.TextField(blank=True)
    treatment_notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.patient} - {self.created_at.date()}"

