"""
seed_data.py — Run this ONCE after migrations to populate demo data.

Usage:
    python manage.py shell < seed_data.py
"""
import os
import django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'core.settings')
django.setup()

from users.models import CustomUser
from events.models import Category, Event
from django.utils import timezone
import datetime

# ── Categories ──────────────────────────────────────────────────────────────
categories = [
    {'name': 'Music',        'slug': 'music',        'icon': 'bi-music-note-beamed'},
    {'name': 'Technology',   'slug': 'technology',   'icon': 'bi-cpu'},
    {'name': 'Sports',       'slug': 'sports',       'icon': 'bi-trophy'},
    {'name': 'Food & Drink', 'slug': 'food-drink',   'icon': 'bi-cup-straw'},
    {'name': 'Arts',         'slug': 'arts',         'icon': 'bi-palette'},
    {'name': 'Business',     'slug': 'business',     'icon': 'bi-briefcase'},
    {'name': 'Health',       'slug': 'health',       'icon': 'bi-heart-pulse'},
    {'name': 'Education',    'slug': 'education',    'icon': 'bi-book'},
]

for cat in categories:
    Category.objects.get_or_create(slug=cat['slug'], defaults=cat)
print(f"✅ Created {len(categories)} categories")

# ── Admin superuser ─────────────────────────────────────────────────────────
if not CustomUser.objects.filter(username='admin').exists():
    CustomUser.objects.create_superuser(
        username='admin',
        email='admin@eventhub.com',
        password='admin123',
        role='admin',
        first_name='Admin',
        last_name='User',
    )
    print("✅ Superuser created: admin / admin123")
else:
    print("ℹ️  Admin user already exists")

# ── Demo organizer ──────────────────────────────────────────────────────────
if not CustomUser.objects.filter(username='organizer1').exists():
    org = CustomUser.objects.create_user(
        username='organizer1',
        email='organizer@eventhub.com',
        password='organizer123',
        role='organizer',
        first_name='Event',
        last_name='Organizer',
    )
    print("✅ Organizer created: organizer1 / organizer123")
else:
    org = CustomUser.objects.get(username='organizer1')
    print("ℹ️  Organizer already exists")

# ── Demo events ─────────────────────────────────────────────────────────────
tech_cat  = Category.objects.get(slug='technology')
music_cat = Category.objects.get(slug='music')

sample_events = [
    {
        'title':       'Django & React Full-Stack Workshop',
        'slug':        'django-react-workshop',
        'description': 'A hands-on workshop covering Django REST Framework + React. Build a complete app from scratch. Perfect for intermediate developers looking to level up.',
        'location':    'Tech Hub, Coimbatore',
        'date':        timezone.now().date() + datetime.timedelta(days=15),
        'time':        datetime.time(10, 0),
        'price':       499,
        'capacity':    50,
        'category':    tech_cat,
        'status':      'published',
    },
    {
        'title':       'Classical Carnatic Music Night',
        'slug':        'carnatic-music-night',
        'description': 'An enchanting evening of Classical Carnatic music performed by renowned artists. Experience the rich tradition of South Indian classical music.',
        'location':    'Town Hall Auditorium, Coimbatore',
        'date':        timezone.now().date() + datetime.timedelta(days=22),
        'time':        datetime.time(18, 30),
        'price':       200,
        'capacity':    200,
        'category':    music_cat,
        'status':      'published',
    },
    {
        'title':       'Free AI & Machine Learning Seminar',
        'slug':        'ai-ml-seminar',
        'description': 'Free seminar covering the basics of Artificial Intelligence and Machine Learning. Open to students and professionals. Certificate of participation provided.',
        'location':    'PSG College of Technology, Coimbatore',
        'date':        timezone.now().date() + datetime.timedelta(days=8),
        'time':        datetime.time(9, 0),
        'price':       0,
        'capacity':    150,
        'category':    tech_cat,
        'status':      'published',
    },
]

for ev_data in sample_events:
    if not Event.objects.filter(slug=ev_data['slug']).exists():
        Event.objects.create(organizer=org, **ev_data)
        print(f"✅ Event created: {ev_data['title']}")
    else:
        print(f"ℹ️  Event already exists: {ev_data['title']}")

print("\n🎉 Seed data loaded successfully!")
print("─" * 40)
print("Login credentials:")
print("  Admin:     admin / admin123")
print("  Organizer: organizer1 / organizer123")
print("─" * 40)
