from django.db import models

# Create your models here.

class DoctorProfile(models.Model):
    user = models.OneToOneField('accounts.User', on_delete=models.CASCADE)
    specialization = models.CharField(max_length=100)
    experience = models.IntegerField()
    available_from = models.TimeField(null=True, blank=True)
    available_to = models.TimeField(null=True, blank=True)

    def __str__(self):
        return self.user.username
    
class Prescription(models.Model):
    appointment = models.OneToOneField('appointments.Appointment', on_delete=models.CASCADE)
    medicines = models.TextField()
    instructions = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    sent_to_pharmacy = models.BooleanField(default=False)


