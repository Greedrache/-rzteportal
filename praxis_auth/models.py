from pyclbr import Class
from django.db import models

# Create your models here.


class Doctor(models.Model):
    title = models.CharField(max_length=10)
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    specialty = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    

class Patient(models.Model):
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    date_of_birth = models.DateField()
    email = models.EmailField(unique=True)


class Appointment(models.Model):
    doctor = models.ForeignKey(Doctor, on_delete=models.CASCADE)
    patient_name = models.CharField(max_length=100)
    time = models.DateTimeField()
    description = models.TextField()
    date = models.DateField()
    created_at = models.DateTimeField(auto_now_add=True)