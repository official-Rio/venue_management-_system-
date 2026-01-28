from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib import messages
from django.http import JsonResponse
from venues.models import Venue
from .models import Booking
from .forms import BookingForm


@login_required
def book_venue(request, pk):
    """Booking form view - only for authenticated users (not admin)"""
    # Prevent admin from booking
    if request.user.is_staff and request.user.is_superuser:
        messages.error(request, 'Admin users cannot place bookings. Use the admin panel to manage venues.')
        return redirect('home')
    
    venue = get_object_or_404(Venue, pk=pk)
    
    if request.method == 'POST':
        form = BookingForm(request.POST)
        if form.is_valid():
            booking = form.save(commit=False)
            booking.user = request.user
            booking.venue = venue
            booking.save()
            messages.success(request, 'Booking request submitted! Admin will review it.')
            return redirect('dashboard')
    else:
        form = BookingForm()
    
    context = {
        'form': form,
        'venue': venue
    }
    return render(request, 'bookings/book_venue.html', context)


@login_required
def dashboard(request):
    """User dashboard showing their bookings"""
    bookings = Booking.objects.filter(user=request.user).select_related('venue')
    context = {
        'bookings': bookings,
        'total_bookings': bookings.count(),
        'pending_bookings': bookings.filter(status='pending').count(),
        'approved_bookings': bookings.filter(status='approved').count(),
        'rejected_bookings': bookings.filter(status='rejected').count(),
    }
    return render(request, 'bookings/dashboard.html', context)


def is_admin(user):
    """Check if user is admin"""
    return user.is_staff and user.is_superuser


@login_required
@user_passes_test(is_admin)
def admin_dashboard(request):
    """Custom admin dashboard for approving bookings and managing venues"""
    pending_bookings = Booking.objects.filter(status='pending').select_related('user', 'venue').order_by('-created_at')
    approved_bookings = Booking.objects.filter(status='approved').select_related('user', 'venue').order_by('-created_at')[:10]
    rejected_bookings = Booking.objects.filter(status='rejected').select_related('user', 'venue').order_by('-created_at')[:10]
    all_venues = Venue.objects.all().order_by('name')
    
    total_pending = pending_bookings.count()
    total_approved = Booking.objects.filter(status='approved').count()
    total_rejected = Booking.objects.filter(status='rejected').count()
    total_bookings = Booking.objects.count()
    
    context = {
        'pending_bookings': pending_bookings,
        'approved_bookings': approved_bookings,
        'rejected_bookings': rejected_bookings,
        'all_venues': all_venues,
        'total_pending': total_pending,
        'total_approved': total_approved,
        'total_rejected': total_rejected,
        'total_bookings': total_bookings,
    }
    return render(request, 'admin/admin_dashboard.html', context)


@login_required
@user_passes_test(is_admin)
def approve_booking(request, booking_id):
    """Approve a booking request"""
    booking = get_object_or_404(Booking, id=booking_id)
    
    if request.method == 'POST':
        feedback = request.POST.get('feedback', '')
        booking.status = 'approved'
        booking.admin_feedback = feedback
        booking.save()
        messages.success(request, f'Booking from {booking.user.username} has been approved!')
        return redirect('admin_dashboard')
    
    context = {'booking': booking}
    return render(request, 'admin/approve_booking.html', context)


@login_required
@user_passes_test(is_admin)
def reject_booking(request, booking_id):
    """Reject a booking request"""
    booking = get_object_or_404(Booking, id=booking_id)
    
    if request.method == 'POST':
        feedback = request.POST.get('feedback', '')
        booking.status = 'rejected'
        booking.admin_feedback = feedback
        booking.save()
        messages.success(request, f'Booking from {booking.user.username} has been rejected.')
        return redirect('admin_dashboard')
    
    context = {'booking': booking}
    return render(request, 'admin/reject_booking.html', context)
