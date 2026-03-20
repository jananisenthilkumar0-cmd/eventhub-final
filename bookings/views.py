# bookings/views.py
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages

from events.models import Event
from .models import Booking
from .forms import BookingForm


# ── Book Event ──────────────────────────────────────────────────────────────────
@login_required
def book_event(request, slug):
    event = get_object_or_404(Event, slug=slug, status='published')

    # Prevent organizer from booking their own event
    if event.organizer == request.user:
        messages.error(request, "You cannot book your own event.")
        return redirect('event_detail', slug=slug)

    # Check if already booked
    existing = Booking.objects.filter(event=event, user=request.user, status='confirmed').first()
    if existing:
        messages.info(request, "You have already booked this event.")
        return redirect('booking_detail', pk=existing.pk)

    available = event.available_tickets
    if available <= 0:
        messages.error(request, "Sorry, this event is fully booked.")
        return redirect('event_detail', slug=slug)

    if request.method == 'POST':
        form = BookingForm(request.POST, max_tickets=available)
        if form.is_valid():
            tickets = form.cleaned_data['tickets']
            if tickets > available:
                messages.error(request, f"Only {available} tickets available.")
            else:
                booking = form.save(commit=False)
                booking.user  = request.user
                booking.event = event
                booking.status = 'confirmed'
                booking.save()
                messages.success(request, f"Booking confirmed! Reference: {booking.booking_ref}")
                return redirect('booking_confirmation', pk=booking.pk)
    else:
        form = BookingForm(max_tickets=available)

    return render(request, 'bookings/book_event.html', {
        'event':     event,
        'form':      form,
        'available': available,
    })


# ── Booking Confirmation ────────────────────────────────────────────────────────
@login_required
def booking_confirmation(request, pk):
    booking = get_object_or_404(Booking, pk=pk, user=request.user)
    return render(request, 'bookings/booking_confirmation.html', {'booking': booking})


# ── Booking Detail ──────────────────────────────────────────────────────────────
@login_required
def booking_detail(request, pk):
    booking = get_object_or_404(Booking, pk=pk, user=request.user)
    return render(request, 'bookings/booking_detail.html', {'booking': booking})


# ── Cancel Booking ──────────────────────────────────────────────────────────────
@login_required
def cancel_booking(request, pk):
    booking = get_object_or_404(Booking, pk=pk, user=request.user)

    if booking.status == 'cancelled':
        messages.info(request, "This booking is already cancelled.")
        return redirect('user_dashboard')

    if request.method == 'POST':
        booking.status = 'cancelled'
        booking.save()
        messages.success(request, f"Booking {booking.booking_ref} cancelled.")
        return redirect('user_dashboard')

    return render(request, 'bookings/cancel_booking.html', {'booking': booking})


# ── All Bookings for an Event (Organizer/Admin) ─────────────────────────────────
@login_required
def event_bookings(request, slug):
    event = get_object_or_404(Event, slug=slug)

    if event.organizer != request.user and not request.user.is_admin_user:
        messages.error(request, "Access denied.")
        return redirect('home')

    bookings = Booking.objects.filter(event=event).order_by('-booked_at')
    return render(request, 'bookings/event_bookings.html', {
        'event':    event,
        'bookings': bookings,
    })
