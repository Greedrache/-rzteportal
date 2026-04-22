from django.urls import path
from . import views


urlpatterns = [
    path('doctors/', views.DoctorViewSet.as_view({'get': 'list', 'post': 'create'}), name='doctor-list'),
    path('doctors/<int:pk>/', views.DoctorViewSet.as_view({'get': 'retrieve', 'put': 'update', 'delete': 'destroy'}), name='doctor-detail'),

    path('patients/', views.PatientViewSet.as_view({'get': 'list', 'post': 'create'}), name='patient-list'),
    path('patients/<int:pk>/', views.PatientViewSet.as_view({'get': 'retrieve', 'put': 'update', 'delete': 'destroy'}), name='patient-detail'),

    path('appointments/', views.AppointmentViewSet.as_view({'get': 'list', 'post': 'create'}), name='appointment-list'),
    path('appointments/<int:pk>/', views.AppointmentViewSet.as_view({'get': 'retrieve', 'put': 'update', 'delete': 'destroy'}), name='appointment-detail'),
]