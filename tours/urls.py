from django.urls import path
from . import views

urlpatterns = [
    path('', views.tour_list, name='tour_list'),
    path('<int:pk>/', views.tour_detail, name='tour_detail'),

    path('add/', views.add_tour, name='add_tour'),
    path('edit/<int:pk>/', views.edit_tour, name='edit_tour'),
    path('delete/<int:pk>/', views.delete_tour, name='delete_tour'),
]