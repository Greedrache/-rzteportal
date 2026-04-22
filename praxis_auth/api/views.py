from django.shortcuts import render

# Create your views here.
from rest_framework import viewsets
from praxis_auth.models import Appointment, Doctor, Patient


class DoctorViewSet(viewsets.ModelViewSet):
    queryset = Doctor.objects.all()

class PatientViewSet(viewsets.ModelViewSet):
    queryset = Patient.objects.all()

class AppointmentViewSet(viewsets.ModelViewSet):
    queryset = Appointment.objects.all()