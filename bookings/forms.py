# bookings/forms.py
from django import forms
from .models import Booking


class BookingForm(forms.ModelForm):
    class Meta:
        model  = Booking
        fields = ['tickets', 'notes']
        widgets = {
            'tickets': forms.NumberInput(attrs={
                'class': 'form-control', 'min': '1', 'value': '1'
            }),
            'notes': forms.Textarea(attrs={
                'class': 'form-control', 'rows': 2,
                'placeholder': 'Any special requirements? (optional)'
            }),
        }

    def __init__(self, *args, max_tickets=None, **kwargs):
        super().__init__(*args, **kwargs)
        if max_tickets is not None:
            self.fields['tickets'].widget.attrs['max'] = max_tickets
            self.fields['tickets'].help_text = f"Maximum {max_tickets} tickets available."

    def clean_tickets(self):
        tickets = self.cleaned_data['tickets']
        if tickets < 1:
            raise forms.ValidationError("You must book at least 1 ticket.")
        return tickets
