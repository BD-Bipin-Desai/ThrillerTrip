from django.shortcuts import render, redirect

from tours.models import TourPackage

from bookings.models import Booking

from django.contrib.auth.decorators import login_required

from .forms import ContactForm

from django.contrib import messages

# Home Page
def home(request):

    tours = TourPackage.objects.all().order_by('-created_at')[:6]

    context = {
        'tours': tours
    }

    return render(
        request,
        'core/home.html',
        context
    )


# Dashboard
@login_required
def dashboard(request):

    context = {}

    # Tourist Dashboard

    if request.user.profile.role == 'TOURIST':

        total_bookings = Booking.objects.filter(
            user=request.user
        ).count()

        recent_bookings = Booking.objects.filter(
            user=request.user
        ).order_by('-booking_date')[:5]

        context = {
            'total_bookings': total_bookings,
            'recent_bookings': recent_bookings,
        }

    # Tour Operator Dashboard

    elif request.user.profile.role == 'TOUR_OPERATOR':

        my_tours = TourPackage.objects.filter(
            operator=request.user
        )

        total_tours = my_tours.count()

        total_bookings = Booking.objects.filter(
            tour__operator=request.user
        ).count()

        recent_tours = my_tours.order_by('-created_at')[:5]

        context = {
            'total_tours': total_tours,
            'total_bookings': total_bookings,
            'recent_tours': recent_tours,
        }

    return render(
        request,
        'core/dashboard.html',
        context
    )

# About Page
def about(request):

    return render(
        request,
        'core/about.html'
    )


# Contact Page
def contact(request):

    if request.method == 'POST':

        form = ContactForm(request.POST)

        if form.is_valid():

            form.save()

            messages.success(
                request,
                'Inquiry submitted successfully.'
            )

            return redirect('contact')

    else:

        form = ContactForm()

    context = {
        'form': form
    }

    return render(
        request,
        'core/contact.html',
        context
    )