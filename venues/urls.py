from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('<int:pk>/', views.venue_detail, name='venue_detail'),
    path('admin/manage/', views.manage_venues, name='manage_venues'),
    path('admin/add/', views.add_venue, name='add_venue'),
    path('admin/<int:pk>/edit/', views.edit_venue, name='edit_venue'),
    path('admin/<int:pk>/delete/', views.delete_venue, name='delete_venue'),
]
