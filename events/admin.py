# events/admin.py
from django.contrib import admin
from .models import Event, Category


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display  = ('name', 'slug')
    prepopulated_fields = {'slug': ('name',)}


@admin.register(Event)
class EventAdmin(admin.ModelAdmin):
    list_display  = ('title', 'organizer', 'date', 'status', 'capacity', 'price')
    list_filter   = ('status', 'category', 'date')
    search_fields = ('title', 'location', 'organizer__username')
    prepopulated_fields = {'slug': ('title',)}
    date_hierarchy = 'date'
