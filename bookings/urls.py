from django.urls import path

from . import views


urlpatterns = [

    path(
        'create/<int:pk>/',
        views.create_booking,
        name='create_booking'
    ),

    path(
        'history/',
        views.booking_history,
        name='booking_history'
    ),

    path(
        'cancel/<int:pk>/',
        views.cancel_booking,
        name='cancel_booking'
    ),

    path(
        'review/<int:pk>/',
        views.add_review,
        name='add_review'
    ),

    path(
        'payment/<int:pk>/',
        views.make_payment,
        name='make_payment'
    ),

    path(
        'payment-success/<int:pk>/',
        views.payment_success,
        name='payment_success'
    ),
]