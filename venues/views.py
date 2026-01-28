from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib import messages
from .models import Venue
from .forms import VenueForm


def home(request):
    """Home page with venue list"""
    venues = Venue.objects.all()
    context = {
        'venues': venues,
        'authenticated': request.user.is_authenticated
    }
    return render(request, 'venues/home.html', context)


@login_required
def venue_detail(request, pk):
    """Detailed venue view - only for authenticated users"""
    venue = get_object_or_404(Venue, pk=pk)
    context = {'venue': venue}
    return render(request, 'venues/venue_detail.html', context)


def is_admin(user):
    """Check if user is admin"""
    return user.is_staff and user.is_superuser


@login_required
@user_passes_test(is_admin)
def manage_venues(request):
    """Admin page to manage venues"""
    venues = Venue.objects.all().order_by('-created_at')
    context = {'venues': venues}
    return render(request, 'venues/manage_venues.html', context)


@login_required
@user_passes_test(is_admin)
def add_venue(request):
    """Add new venue - admin only"""
    if request.method == 'POST':
        form = VenueForm(request.POST)
        if form.is_valid():
            venue = form.save()
            messages.success(request, f'Venue "{venue.name}" has been added successfully!')
            return redirect('manage_venues')
        else:
            messages.error(request, 'Please fix the errors below.')
    else:
        form = VenueForm()
    
    context = {'form': form, 'title': 'Add New Venue'}
    return render(request, 'venues/venue_form.html', context)


@login_required
@user_passes_test(is_admin)
def edit_venue(request, pk):
    """Edit venue - admin only"""
    venue = get_object_or_404(Venue, pk=pk)
    
    if request.method == 'POST':
        form = VenueForm(request.POST, instance=venue)
        if form.is_valid():
            form.save()
            messages.success(request, f'Venue "{venue.name}" has been updated successfully!')
            return redirect('manage_venues')
        else:
            messages.error(request, 'Please fix the errors below.')
    else:
        form = VenueForm(instance=venue)
    
    context = {'form': form, 'title': 'Edit Venue', 'venue': venue}
    return render(request, 'venues/venue_form.html', context)


@login_required
@user_passes_test(is_admin)
def delete_venue(request, pk):
    """Delete venue - admin only"""
    venue = get_object_or_404(Venue, pk=pk)
    
    if request.method == 'POST':
        venue_name = venue.name
        venue.delete()
        messages.success(request, f'Venue "{venue_name}" has been deleted successfully!')
        return redirect('manage_venues')
    
    context = {'venue': venue}
    return render(request, 'venues/delete_venue.html', context)
