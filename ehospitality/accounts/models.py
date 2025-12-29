from django.db import models
from django.contrib.auth.models import AbstractUser

# Create your models here.

class User(AbstractUser):
    role = models.CharField(max_length=10,choices=(('admin','Admin'),('doctor','Doctor'),('patient','Patient')),default='patient')
    phone = models.CharField(max_length=15, null=True, blank=True)
