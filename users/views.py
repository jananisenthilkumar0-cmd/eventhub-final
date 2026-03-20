# users/views.py
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.core.paginator import Paginator

from .forms import RegisterForm, LoginForm, ProfileUpdateForm
from .models import CustomUser
from events.models import Event
from bookings.models import Booking


# ── Register ────────────────────────────────────────────────────────────────────
def register_view(request):
    if request.user.is_authenticated:
        return redirect('home')
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, f'Welcome, {user.first_name or user.username}! Account created.')
            return redirect('home')
    else:
        form = RegisterForm()
    return render(request, 'users/register.html', {'form': form})


# ── Login ───────────────────────────────────────────────────────────────────────
def login_view(request):
    if request.user.is_authenticated:
        return redirect('home')
    if request.method == 'POST':
        form = LoginForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            messages.success(request, f'Welcome back, {user.first_name or user.username}!')
            next_url = request.GET.get('next', 'home')
            return redirect(next_url)
        else:
            messages.error(request, 'Invalid username or password.')
    else:
        form = LoginForm()
    return render(request, 'users/login.html', {'form': form})


# ── Logout ──────────────────────────────────────────────────────────────────────
@login_required
def logout_view(request):
    logout(request)
    messages.info(request, 'You have been logged out.')
    return redirect('login')


# ── Profile ─────────────────────────────────────────────────────────────────────
@login_required
def profile_view(request):
    if request.method == 'POST':
        form = ProfileUpdateForm(request.POST, request.FILES, instance=request.user)
        if form.is_valid():
            form.save()
            messages.success(request, 'Profile updated successfully.')
            return redirect('profile')
    else:
        form = ProfileUpdateForm(instance=request.user)
    return render(request, 'users/profile.html', {'form': form})


# ── Admin Dashboard ─────────────────────────────────────────────────────────────
@login_required
def admin_dashboard(request):
    if not request.user.is_admin_user:
        messages.error(request, 'Access denied.')
        return redirect('home')

    users    = CustomUser.objects.all().order_by('-date_joined')
    events   = Event.objects.all().order_by('-created_at')
    bookings = Booking.objects.all().order_by('-booked_at')

    context = {
        'total_users':    users.count(),
        'total_events':   events.count(),
        'total_bookings': bookings.count(),
        'total_revenue':  sum(b.total_price for b in bookings if b.status == 'confirmed'),
        'recent_users':   users[:5],
        'recent_events':  events[:5],
        'recent_bookings': bookings[:10],
    }
    return render(request, 'users/admin_dashboard.html', context)


# ── Manage Users (Admin) ────────────────────────────────────────────────────────
@login_required
def manage_users(request):
    if not request.user.is_admin_user:
        messages.error(request, 'Access denied.')
        return redirect('home')

    users     = CustomUser.objects.all().order_by('-date_joined')
    paginator = Paginator(users, 10)
    page      = request.GET.get('page')
    users     = paginator.get_page(page)
    return render(request, 'users/manage_users.html', {'users': users})


# ── Toggle User Role (Admin) ────────────────────────────────────────────────────
@login_required
def toggle_user_role(request, user_id):
    if not request.user.is_admin_user:
        messages.error(request, 'Access denied.')
        return redirect('home')

    target = get_object_or_404(CustomUser, id=user_id)
    new_role = request.POST.get('role')
    if new_role in ['admin', 'organizer', 'user']:
        target.role = new_role
        target.save()
        messages.success(request, f"{target.username}'s role updated to {new_role}.")
    return redirect('manage_users')


# ── Organizer Dashboard ─────────────────────────────────────────────────────────
@login_required
def organizer_dashboard(request):
    if not (request.user.is_organizer or request.user.is_admin_user):
        messages.error(request, 'Access denied.')
        return redirect('home')

    my_events   = Event.objects.filter(organizer=request.user).order_by('-created_at')
    my_bookings = Booking.objects.filter(event__organizer=request.user).order_by('-booked_at')

    context = {
        'total_events':   my_events.count(),
        'total_bookings': my_bookings.count(),
        'total_revenue':  sum(b.total_price for b in my_bookings if b.status == 'confirmed'),
        'my_events':      my_events[:5],
        'recent_bookings': my_bookings[:10],
    }
    return render(request, 'users/organizer_dashboard.html', context)


# ── User Dashboard ──────────────────────────────────────────────────────────────
@login_required
def user_dashboard(request):
    my_bookings = Booking.objects.filter(user=request.user).order_by('-booked_at')
    context = {
        'total_bookings':     my_bookings.count(),
        'confirmed_bookings': my_bookings.filter(status='confirmed').count(),
        'cancelled_bookings': my_bookings.filter(status='cancelled').count(),
        'my_bookings':        my_bookings,
    }
    return render(request, 'users/user_dashboard.html', context)
