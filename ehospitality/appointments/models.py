from django.db import models

# Create your models here.

class Appointment(models.Model):
    patient = models.ForeignKey('patients.PatientProfile', on_delete=models.CASCADE)
    doctor = models.ForeignKey('doctors.DoctorProfile', on_delete=models.CASCADE)
    date = models.DateField()
    time = models.TimeField()
    status = models.CharField(max_length=20, default='Pending')

    def __str__(self):
        return f"{self.patient} - {self.doctor}"
