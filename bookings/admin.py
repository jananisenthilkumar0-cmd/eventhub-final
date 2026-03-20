# bookings/admin.py
from django.contrib import admin
from .models import Booking


@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display  = ('booking_ref', 'user', 'event', 'tickets', 'total_price', 'status', 'booked_at')
    list_filter   = ('status', 'booked_at')
    search_fields = ('user__username', 'event__title')
    readonly_fields = ('booked_at',)
