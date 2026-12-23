from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.forms import UserCreationForm

def register(request):
    if request.method == 'POST':
        username = request.POST.get('username', '').strip()
        password = request.POST.get('password', '')
        password2 = request.POST.get('password2', '')

        error = None

        if not username or not password:
            error = 'Username or password is wrong'

        elif password != password2:
            error = 'Password does not match'

        elif User.objects.filter(username=username).exists():
            error = f'Username {username} already exists'

        if error:
            return render(request, 'accounts/register.html', {'error': error})

        form = UserCreationForm(data={
            'username': username,
            'password1': password,
            'password2': password2,
        })
        if form.is_valid():
            form.save()
            return redirect('login')

        error = next(iter(form.errors.values()))[0]
        return render(request, 'accounts/register.html', {'error': error})

    return render(request, 'accounts/register.html')


def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username', '').strip()
        password = request.POST.get('password', '')

        user = authenticate(request, username=username, password=password)

        if not user:
            return render(request, 'accounts/login.html',{'error': "wrong pass or user"})

        login(request, user)
        return redirect('hospital_home')

    return render(request, 'accounts/login.html')


def logout_view(request):
    if request.method == 'POST':
        logout(request)
    return redirect('login')
