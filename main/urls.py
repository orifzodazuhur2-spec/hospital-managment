from django.urls import path
from . import views

urlpatterns = [
    path('', views.doctor_list, name='hospital_home'),
    path('departments/', views.department_list, name='department_list'),
    path('doctors/', views.doctor_list, name='doctor_list'),
    path('doctors/<int:doctor_id>/', views.doctor_detail, name='doctor_detail'),
    path('doctors/<int:doctor_id>/appointment/', views.appointment_create, name='appointment_create'),
    path('appointments/', views.appointment_list, name='appointment_list'),
]
