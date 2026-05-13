from django.shortcuts import (
    render,
    redirect,
    get_object_or_404
)

from django.contrib.auth.decorators import login_required
from django.contrib import messages

from .models import TourPackage
from bookings.models import Review
from .forms import TourForm
from bookings.forms import BookingForm, ReviewForm

# Tour List
def tour_list(request):

    tours = TourPackage.objects.all().order_by('-created_at')

    # Search by title

    search_query = request.GET.get('search')

    if search_query:

        tours = tours.filter(
            title__icontains=search_query
        )

    # Filter by location

    location = request.GET.get('location')

    if location:

        tours = tours.filter(
            location__icontains=location
        )

    # Filter by max price

    max_price = request.GET.get('max_price')

    if max_price:

        tours = tours.filter(
            price__lte=max_price
        )

    context = {
        'tours': tours
    }

    return render(
        request,
        'tours/tour_list.html',
        context
    )


# Tour Detail
def tour_detail(request, pk):

    tour = get_object_or_404(
        TourPackage,
        id=pk
    )

    reviews = Review.objects.filter(
        tour=tour
    ).order_by('-created_at')

    # Calculate average rating

    average_rating = 0

    if reviews.exists():

        total = 0

        for review in reviews:

            total += review.rating

        average_rating = round(
            total / reviews.count(),
            1
        )

    context = {
        'tour': tour,
        'reviews': reviews,
        'average_rating': average_rating,
    }

    return render(
        request,
        'tours/tour_detail.html',
        context
    )


# Add Tour
@login_required
def add_tour(request):

    # Only Tour Operators

    if request.user.profile.role != 'TOUR_OPERATOR':

        messages.error(
            request,
            'Only Tour Operators can add tours.'
        )

        return redirect('tour_list')

    if request.method == 'POST':

        form = TourForm(
            request.POST,
            request.FILES
        )

        if form.is_valid():

            tour = form.save(commit=False)

            tour.operator = request.user

            tour.save()

            messages.success(
                request,
                'Tour added successfully.'
            )

            return redirect('tour_list')

    else:

        form = TourForm()

    context = {
        'form': form
    }

    return render(
        request,
        'tours/add_tour.html',
        context
    )


# Edit Tour
@login_required
def edit_tour(request, pk):

    tour = get_object_or_404(
        TourPackage,
        id=pk
    )

    # Only owner can edit

    if request.user != tour.operator:

        messages.error(
            request,
            'You cannot edit this tour.'
        )

        return redirect('tour_list')

    if request.method == 'POST':

        form = TourForm(
            request.POST,
            request.FILES,
            instance=tour
        )

        if form.is_valid():

            form.save()

            messages.success(
                request,
                'Tour updated successfully.'
            )

            return redirect('tour_detail', pk=tour.id)

    else:

        form = TourForm(instance=tour)

    context = {
        'form': form
    }

    return render(
        request,
        'tours/edit_tour.html',
        context
    )


# Delete Tour
@login_required
def delete_tour(request, pk):

    tour = get_object_or_404(
        TourPackage,
        id=pk
    )

    if request.user != tour.operator:

        messages.error(
            request,
            'You cannot delete this tour.'
        )

        return redirect('tour_list')

    if request.method == 'POST':

        tour.delete()

        messages.success(
            request,
            'Tour deleted successfully.'
        )

        return redirect('tour_list')

    context = {
        'tour': tour
    }

    return render(
        request,
        'tours/delete_tour.html',
        context
    )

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