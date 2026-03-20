# users/models.py
from django.contrib.auth.models import AbstractUser
from django.db import models


class CustomUser(AbstractUser):
    """
    Extended User model with role-based access control.
    Roles: admin, organizer, user
    """
    ROLE_CHOICES = [
        ('admin',     'Admin'),
        ('organizer', 'Organizer'),
        ('user',      'User'),
    ]

    role     = models.CharField(max_length=20, choices=ROLE_CHOICES, default='user')
    phone    = models.CharField(max_length=15, blank=True)
    bio      = models.TextField(blank=True)
    avatar   = models.ImageField(upload_to='avatars/', blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.username} ({self.role})"

    # ── Role helper properties ──────────────────────────────────────────────────
    @property
    def is_admin_user(self):
        return self.role == 'admin'

    @property
    def is_organizer(self):
        return self.role == 'organizer'

    @property
    def is_regular_user(self):
        return self.role == 'user'
