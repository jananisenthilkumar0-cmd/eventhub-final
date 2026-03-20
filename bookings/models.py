# bookings/models.py
from django.db import models
from django.conf import settings
from events.models import Event


class Booking(models.Model):
    """Booking model — links User to Event with ticket count."""
    STATUS_CHOICES = [
        ('confirmed', 'Confirmed'),
        ('cancelled', 'Cancelled'),
        ('pending',   'Pending'),
    ]

    user      = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='bookings'
    )
    event     = models.ForeignKey(
        Event,
        on_delete=models.CASCADE,
        related_name='bookings'
    )
    tickets   = models.PositiveIntegerField(default=1)
    status    = models.CharField(max_length=20, choices=STATUS_CHOICES, default='confirmed')
    booked_at = models.DateTimeField(auto_now_add=True)
    notes     = models.TextField(blank=True)

    class Meta:
        ordering = ['-booked_at']
        # One booking record per user per event
        unique_together = ('user', 'event')

    def __str__(self):
        return f"{self.user.username} → {self.event.title} ({self.tickets} tickets)"

    @property
    def total_price(self):
        return self.event.price * self.tickets

    @property
    def booking_ref(self):
        """Human-readable booking reference."""
        return f"BK-{self.pk:06d}"
