from django.contrib.auth import authenticate
from django.contrib.auth import login as auth_login  
from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth.models import User
from .forms import RegistrationForm
from .loginforms import LoginForm



def login(request):  # Changed from 'login' to avoid naming conflict
    if request.method == 'POST':
        form = LoginForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(request, username=username, password=password)
            if user is not None:
                auth_login(request, user)  # Using the renamed import
                messages.success(request, f"Welcome back, {username}!")
                return redirect('/')  # Change to your desired redirect
    else:
        form = LoginForm()
    
    return render(request, 'login.html', {'form': form})

def register(request):
    if request.method == 'POST':
        form = RegistrationForm(request.POST)
        if form.is_valid():
            try:
                User.objects.create_user(
                    username=form.cleaned_data['username'],
                    email=form.cleaned_data['email'],
                    password=form.cleaned_data['password1']
                )
                messages.success(request, "Registration successful! Please login.")
                return redirect('login')
            except Exception as e:
                # Catch any unexpected database errors
                messages.error(request, "An error occurred during registration. Please try again.")
        else:
            # Form errors will be displayed in the template
            pass
    else:
        form = RegistrationForm()
    
    return render(request, 'register.html', {'form': form})


    





