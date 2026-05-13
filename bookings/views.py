from django.shortcuts import (
    render,
    redirect,
    get_object_or_404
)

from django.contrib.auth.decorators import login_required
from django.contrib import messages
from tours.models import TourPackage

from .models import Booking, Review, Payment
from .forms import BookingForm, ReviewForm

import uuid

# Create Booking
@login_required
def create_booking(request, pk):

    tour = get_object_or_404(
        TourPackage,
        id=pk
    )

    # Only tourists can book

    if request.user.profile.role != 'TOURIST':

        messages.error(
            request,
            'Only tourists can book tours.'
        )

        return redirect('tour_detail', pk=tour.id)

    if request.method == 'POST':

        form = BookingForm(request.POST)

        if form.is_valid():

            persons = form.cleaned_data['persons']

            # Seat validation

            if persons > tour.available_seats:

                messages.error(
                    request,
                    'Not enough seats available.'
                )

                return redirect(
                    'create_booking',
                    pk=tour.id
                )

            total_price = persons * tour.price

            booking = form.save(commit=False)

            booking.user = request.user

            booking.tour = tour

            booking.total_price = total_price

            booking.save()

            # Create payment record

            Payment.objects.create(

                booking=booking,

                payment_id=str(uuid.uuid4())[:8],

                amount=total_price,

                status='PENDING'
            )

            # Reduce seats

            tour.available_seats -= persons

            tour.save()

            messages.success(
                request,
                'Booking created successfully.'
            )

            return redirect('booking_history')

    else:

        form = BookingForm()

    context = {
        'tour': tour,
        'form': form
    }

    return render(
        request,
        'bookings/create_booking.html',
        context
    )


# Booking History
@login_required
def booking_history(request):

    bookings = Booking.objects.filter(
        user=request.user
    ).order_by('-booking_date')

    context = {
        'bookings': bookings
    }

    return render(
        request,
        'bookings/booking_history.html',
        context
    )


# Cancel Booking
@login_required
def cancel_booking(request, pk):

    booking = get_object_or_404(
        Booking,
        id=pk,
        user=request.user
    )

    # Return seats

    booking.tour.available_seats += booking.persons

    booking.tour.save()

    booking.status = 'CANCELLED'

    booking.save()

    messages.success(
        request,
        'Booking cancelled successfully.'
    )

    return redirect('booking_history')

@login_required
def add_review(request, pk):

    tour = get_object_or_404(
        TourPackage,
        id=pk
    )

    # Only tourists can review

    if request.user.profile.role != 'TOURIST':

        messages.error(
            request,
            'Only tourists can add reviews.'
        )

        return redirect(
            'tour_detail',
            pk=tour.id
        )

    # Prevent duplicate reviews

    existing_review = Review.objects.filter(
        user=request.user,
        tour=tour
    ).first()

    if existing_review:

        messages.error(
            request,
            'You already reviewed this tour.'
        )

        return redirect(
            'tour_detail',
            pk=tour.id
        )

    if request.method == 'POST':

        form = ReviewForm(request.POST)

        if form.is_valid():

            review = form.save(commit=False)

            review.user = request.user

            review.tour = tour

            review.save()

            messages.success(
                request,
                'Review added successfully.'
            )

            return redirect(
                'tour_detail',
                pk=tour.id
            )

    else:

        form = ReviewForm()

    context = {
        'form': form,
        'tour': tour
    }

    return render(
        request,
        'bookings/add_review.html',
        context
    )

@login_required
def make_payment(request, pk):

    booking = get_object_or_404(
        Booking,
        id=pk,
        user=request.user
    )

    payment = get_object_or_404(
        Payment,
        booking=booking
    )

    # Prevent duplicate payment

    if payment.status == 'SUCCESS':

        messages.success(
            request,
            'Payment already completed.'
        )

        return redirect('booking_history')

    if request.method == 'POST':

        payment.status = 'SUCCESS'

        payment.save()

        booking.status = 'CONFIRMED'

        booking.save()

        messages.success(
            request,
            'Payment successful.'
        )

        return redirect(
            'payment_success',
            pk=booking.id
        )

    context = {
        'booking': booking,
        'payment': payment
    }

    return render(
        request,
        'bookings/payment.html',
        context
    )

@login_required
def payment_success(request, pk):

    booking = get_object_or_404(
        Booking,
        id=pk,
        user=request.user
    )

    payment = get_object_or_404(
        Payment,
        booking=booking
    )

    context = {
        'booking': booking,
        'payment': payment
    }

    return render(
        request,
        'bookings/payment_success.html',
        context
    )