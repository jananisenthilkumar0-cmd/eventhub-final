# events/forms.py
from django import forms
from django.utils.text import slugify
from .models import Event, Category


class EventForm(forms.ModelForm):
    """Create / Edit event form."""
    date = forms.DateField(widget=forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}))
    time = forms.TimeField(widget=forms.TimeInput(attrs={'type': 'time', 'class': 'form-control'}))

    class Meta:
        model  = Event
        fields = ['title', 'category', 'description', 'location',
                  'date', 'time', 'price', 'capacity', 'image', 'status']
        widgets = {
            'title':       forms.TextInput(attrs={'class': 'form-control'}),
            'category':    forms.Select(attrs={'class': 'form-select'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 4}),
            'location':    forms.TextInput(attrs={'class': 'form-control'}),
            'price':       forms.NumberInput(attrs={'class': 'form-control', 'min': '0', 'step': '0.01'}),
            'capacity':    forms.NumberInput(attrs={'class': 'form-control', 'min': '1'}),
            'image':       forms.FileInput(attrs={'class': 'form-control'}),
            'status':      forms.Select(attrs={'class': 'form-select'}),
        }

    def save(self, commit=True):
        instance = super().save(commit=False)
        # Auto-generate slug from title
        if not instance.slug:
            base_slug = slugify(instance.title)
            slug = base_slug
            counter = 1
            while Event.objects.filter(slug=slug).exclude(pk=instance.pk).exists():
                slug = f"{base_slug}-{counter}"
                counter += 1
            instance.slug = slug
        if commit:
            instance.save()
        return instance


class EventSearchForm(forms.Form):
    """Search and filter form for the event list page."""
    q         = forms.CharField(required=False, widget=forms.TextInput(attrs={
                    'class': 'form-control', 'placeholder': 'Search events...'}))
    category  = forms.ModelChoiceField(
                    queryset=Category.objects.all(), required=False,
                    empty_label='All Categories',
                    widget=forms.Select(attrs={'class': 'form-select'}))
    date_from = forms.DateField(required=False, widget=forms.DateInput(
                    attrs={'type': 'date', 'class': 'form-control'}))
    date_to   = forms.DateField(required=False, widget=forms.DateInput(
                    attrs={'type': 'date', 'class': 'form-control'}))
    free_only = forms.BooleanField(required=False, label='Free events only',
                    widget=forms.CheckboxInput(attrs={'class': 'form-check-input'}))
