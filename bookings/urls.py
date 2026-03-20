# bookings/urls.py
from django.urls import path
from . import views

urlpatterns = [
    path('book/<slug:slug>/',          views.book_event,           name='book_event'),
    path('confirmation/<int:pk>/',     views.booking_confirmation,  name='booking_confirmation'),
    path('detail/<int:pk>/',           views.booking_detail,        name='booking_detail'),
    path('cancel/<int:pk>/',           views.cancel_booking,        name='cancel_booking'),
    path('event/<slug:slug>/bookings/',views.event_bookings,        name='event_bookings'),
]
