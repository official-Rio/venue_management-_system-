from django import forms
from .models import Venue


class VenueForm(forms.ModelForm):
    """Form for creating and editing venues"""
    class Meta:
        model = Venue
        fields = ['name', 'description', 'location', 'price', 'available_from', 'available_to', 'image_url']
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Venue name'
            }),
            'description': forms.Textarea(attrs={
                'class': 'form-control',
                'placeholder': 'Detailed description of the venue',
                'rows': 4
            }),
            'location': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Full address'
            }),
            'price': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'Price per event',
                'step': '0.01'
            }),
            'available_from': forms.DateTimeInput(attrs={
                'type': 'datetime-local',
                'class': 'form-control'
            }),
            'available_to': forms.DateTimeInput(attrs={
                'type': 'datetime-local',
                'class': 'form-control'
            }),
            'image_url': forms.URLInput(attrs={
                'class': 'form-control',
                'placeholder': 'Image URL (e.g., https://images.unsplash.com/...)'
            }),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['name'].label = 'Venue Name'
        self.fields['description'].label = 'Description'
        self.fields['location'].label = 'Location'
        self.fields['price'].label = 'Price per Event ($)'
        self.fields['available_from'].label = 'Available From'
        self.fields['available_to'].label = 'Available To'
        self.fields['image_url'].label = 'Image URL'
