from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from .models import Profile


class RegisterForm(UserCreationForm):
    """User registration form"""
    email = forms.EmailField(required=True)
    phone_number = forms.CharField(max_length=15, required=False)

    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['phone_number'].label = 'Phone Number (Optional)'
        self.fields['password1'].help_text = 'Password must be at least 8 characters'
        self.fields['password2'].help_text = 'Confirm your password'

    def save(self, commit=True):
        user = super().save(commit=False)
        phone_number = self.cleaned_data.get('phone_number')
        
        if commit:
            user.save()
            Profile.objects.create(
                user=user,
                phone_number=phone_number
            )
        return user


class LoginForm(forms.Form):
    """User login form"""
    username = forms.CharField(max_length=150)
    password = forms.CharField(widget=forms.PasswordInput)
