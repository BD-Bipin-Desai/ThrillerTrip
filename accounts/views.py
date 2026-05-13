from django.shortcuts import render, redirect

from django.contrib.auth import (
    login,
    authenticate,
    logout
)

from django.contrib import messages

from .forms import RegisterForm
from .models import Profile

# Register
def register_user(request):

    if request.method == 'POST':

        form = RegisterForm(request.POST)

        if form.is_valid():

            user = form.save()
            Profile.objects.get_or_create(user=user)

            # Save selected role

            role = form.cleaned_data['role']

            user.profile.role = role

            user.profile.save()

            login(request, user)

            messages.success(
                request,
                'Account created successfully.'
            )

            return redirect('home')

    else:

        form = RegisterForm()

    context = {
        'form': form
    }

    return render(
        request,
        'accounts/register.html',
        context
    )


# Login
def login_user(request):

    if request.method == 'POST':

        username = request.POST.get('username')

        password = request.POST.get('password')

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:

            # Create profile if missing

            Profile.objects.get_or_create(user=user)

            login(request, user)

            messages.success(
                request,
                'Login successful.'
            )

            return redirect('home')

        else:

            messages.error(
                request,
                'Invalid username or password.'
            )

    return render(
        request,
        'accounts/login.html'
    )


# Logout
def logout_user(request):

    logout(request)

    messages.success(
        request,
        'Logged out successfully.'
    )

    return redirect('login')