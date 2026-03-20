# events/models.py
from django.db import models
from django.conf import settings
from django.utils import timezone


class Category(models.Model):
    """Event categories (Music, Tech, Sports, etc.)"""
    name = models.CharField(max_length=100, unique=True)
    slug = models.SlugField(unique=True)
    icon = models.CharField(max_length=50, default='bi-tag')  # Bootstrap icon class

    class Meta:
        verbose_name_plural = 'Categories'

    def __str__(self):
        return self.name


class Event(models.Model):
    """Core Event model."""
    STATUS_CHOICES = [
        ('draft',     'Draft'),
        ('published', 'Published'),
        ('cancelled', 'Cancelled'),
        ('completed', 'Completed'),
    ]

    organizer   = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='organized_events'
    )
    category    = models.ForeignKey(
        Category, on_delete=models.SET_NULL, null=True, blank=True,
        related_name='events'
    )
    title       = models.CharField(max_length=200)
    slug        = models.SlugField(unique=True, max_length=220)
    description = models.TextField()
    location    = models.CharField(max_length=300)
    date        = models.DateField()
    time        = models.TimeField()
    price       = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)
    capacity    = models.PositiveIntegerField(default=100)
    image       = models.ImageField(upload_to='events/', blank=True, null=True)
    status      = models.CharField(max_length=20, choices=STATUS_CHOICES, default='published')
    created_at  = models.DateTimeField(auto_now_add=True)
    updated_at  = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-date', '-time']

    def __str__(self):
        return self.title

    @property
    def is_upcoming(self):
        return self.date >= timezone.now().date()

    @property
    def available_tickets(self):
        booked = self.bookings.filter(status='confirmed').aggregate(
            total=models.Sum('tickets')
        )['total'] or 0
        return self.capacity - booked

    @property
    def is_free(self):
        return self.price == 0

    @property
    def booked_count(self):
        return self.bookings.filter(status='confirmed').aggregate(
            total=models.Sum('tickets')
        )['total'] or 0
