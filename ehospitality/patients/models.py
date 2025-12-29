from django.db import models
from accounts.models import User

# Create your models here.

class PatientProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    age = models.IntegerField(null=True, blank=True)
    gender = models.CharField(max_length=10,choices=(("Male","Male"),("Female","Female"),("Other","Other")),blank=True)
    address = models.TextField(blank=True)
    medical_history = models.TextField(blank=True)

    def __str__(self):
        return self.user.username
