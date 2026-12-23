from django.contrib import admin
from .models import Appointment, Department, Doctor

admin.site.register(Department)
admin.site.register(Doctor)
admin.site.register(Appointment)
