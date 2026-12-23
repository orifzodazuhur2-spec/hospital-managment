from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone
from django.utils.dateparse import parse_datetime
from .models import Appointment, Department, Doctor


def department_list(request):
    departments = Department.objects.all()
    return render(request, 'main/department_list.html', {'departments': departments})


def doctor_list(request):
    doctors = Doctor.objects.select_related('department').all()
    return render(request, 'main/doctor_list.html', {'doctors': doctors})


def doctor_detail(request, doctor_id):
    doctor = get_object_or_404(Doctor.objects.select_related('department'), id=doctor_id)
    return render(request, 'main/doctor_detail.html', {'doctor': doctor})


@login_required
def appointment_create(request, doctor_id):
    doctor = get_object_or_404(Doctor, id=doctor_id)

    if request.method == 'POST':
        appoint_date = parse_datetime(request.POST.get('appoint_date', ''))

        if not appoint_date:
            error = 'Enter a valid appointment date and time'
        else:
            if timezone.is_naive(appoint_date):
                appoint_date = timezone.make_aware(appoint_date)

            if appoint_date <= timezone.now():
                error = 'Appointment date must be in the future'
            else:
                Appointment.objects.create(
                    doctor=doctor,
                    user=request.user,
                    appoint_date=appoint_date
                )
                return redirect('appointment_list')

        return render(request, 'main/appointment_form.html', {'doctor': doctor, 'error': error})

    return render(request, 'main/appointment_form.html', {'doctor': doctor})


@login_required
def appointment_list(request):
    appointments = Appointment.objects.filter(user=request.user).select_related(
        'doctor',
        'doctor__department'
    ).order_by('-appoint_date')
    return render(request, 'main/appointment_list.html', {'appointments': appointments})
