# events/views.py
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.core.paginator import Paginator
from django.db.models import Q

from .models import Event, Category
from .forms import EventForm, EventSearchForm
from bookings.models import Booking


# ── Home Page ───────────────────────────────────────────────────────────────────
def home(request):
    featured_events = Event.objects.filter(
        status='published'
    ).order_by('-created_at')[:6]
    categories = Category.objects.all()
    context = {
        'featured_events': featured_events,
        'categories':      categories,
        'total_events':    Event.objects.filter(status='published').count(),
    }
    return render(request, 'home.html', context)


# ── Event List ──────────────────────────────────────────────────────────────────
def event_list(request):
    events = Event.objects.filter(status='published')
    form   = EventSearchForm(request.GET)

    if form.is_valid():
        q = form.cleaned_data.get('q')
        category  = form.cleaned_data.get('category')
        date_from = form.cleaned_data.get('date_from')
        date_to   = form.cleaned_data.get('date_to')
        free_only = form.cleaned_data.get('free_only')

        if q:
            events = events.filter(
                Q(title__icontains=q) |
                Q(description__icontains=q) |
                Q(location__icontains=q)
            )
        if category:
            events = events.filter(category=category)
        if date_from:
            events = events.filter(date__gte=date_from)
        if date_to:
            events = events.filter(date__lte=date_to)
        if free_only:
            events = events.filter(price=0)

    paginator = Paginator(events, 9)
    page      = request.GET.get('page')
    events    = paginator.get_page(page)

    return render(request, 'events/event_list.html', {
        'events':     events,
        'form':       form,
        'categories': Category.objects.all(),
    })


# ── Event Detail ────────────────────────────────────────────────────────────────
def event_detail(request, slug):
    event = get_object_or_404(Event, slug=slug, status='published')
    user_booking = None
    if request.user.is_authenticated:
        user_booking = Booking.objects.filter(
            event=event, user=request.user, status='confirmed'
        ).first()
    related = Event.objects.filter(
        category=event.category, status='published'
    ).exclude(pk=event.pk)[:3]

    return render(request, 'events/event_detail.html', {
        'event':        event,
        'user_booking': user_booking,
        'related':      related,
    })


# ── Create Event ────────────────────────────────────────────────────────────────
@login_required
def event_create(request):
    if not (request.user.is_organizer or request.user.is_admin_user):
        messages.error(request, 'Only organizers can create events.')
        return redirect('event_list')

    if request.method == 'POST':
        form = EventForm(request.POST, request.FILES)
        if form.is_valid():
            event = form.save(commit=False)
            event.organizer = request.user
            event.save()
            messages.success(request, f'Event "{event.title}" created successfully!')
            return redirect('event_detail', slug=event.slug)
    else:
        form = EventForm()

    return render(request, 'events/event_form.html', {'form': form, 'action': 'Create'})


# ── Edit Event ──────────────────────────────────────────────────────────────────
@login_required
def event_edit(request, slug):
    event = get_object_or_404(Event, slug=slug)

    # Only organizer or admin can edit
    if event.organizer != request.user and not request.user.is_admin_user:
        messages.error(request, 'You do not have permission to edit this event.')
        return redirect('event_detail', slug=slug)

    if request.method == 'POST':
        form = EventForm(request.POST, request.FILES, instance=event)
        if form.is_valid():
            form.save()
            messages.success(request, f'Event "{event.title}" updated successfully!')
            return redirect('event_detail', slug=event.slug)
    else:
        form = EventForm(instance=event)

    return render(request, 'events/event_form.html', {
        'form':  form,
        'event': event,
        'action': 'Edit',
    })


# ── Delete Event ────────────────────────────────────────────────────────────────
@login_required
def event_delete(request, slug):
    event = get_object_or_404(Event, slug=slug)

    if event.organizer != request.user and not request.user.is_admin_user:
        messages.error(request, 'You do not have permission to delete this event.')
        return redirect('event_detail', slug=slug)

    if request.method == 'POST':
        title = event.title
        event.delete()
        messages.success(request, f'Event "{title}" deleted.')
        return redirect('event_list')

    return render(request, 'events/event_confirm_delete.html', {'event': event})


# ── My Events (Organizer) ───────────────────────────────────────────────────────
@login_required
def my_events(request):
    if not (request.user.is_organizer or request.user.is_admin_user):
        messages.error(request, 'Access denied.')
        return redirect('home')

    events    = Event.objects.filter(organizer=request.user).order_by('-created_at')
    paginator = Paginator(events, 10)
    page      = request.GET.get('page')
    events    = paginator.get_page(page)
    return render(request, 'events/my_events.html', {'events': events})
