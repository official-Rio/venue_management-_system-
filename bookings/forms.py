from django import forms
from .models import Booking


class BookingForm(forms.ModelForm):
    """Booking form for users to book venues"""
    class Meta:
        model = Booking
        fields = ['booking_date']
        widgets = {
            'booking_date': forms.DateTimeInput(attrs={
                'type': 'datetime-local',
                'class': 'form-control'
            })
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['booking_date'].label = 'Booking Date & Time'
