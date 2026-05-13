from django.urls import path
from .views import (
    home,
    dashboard,
    about,
    contact
)

urlpatterns = [
    path('', home, name='home'),
    path('dashboard/', dashboard, name='dashboard'),

    path('about/', about, name='about'),
    path('contact/', contact, name='contact'),
]