from django import forms
from django.contrib.auth.models import User
from django.core.exceptions import ValidationError

class RegistrationForm(forms.Form):
    username = forms.CharField(
        max_length=150,
        widget=forms.TextInput(attrs={'placeholder': 'Enter username','autocomplete': 'username'})
    )
    email = forms.EmailField(
        widget=forms.EmailInput(attrs={'placeholder': 'Enter email','autocomplete': 'email'})
    )
    password1 = forms.CharField(
        widget=forms.PasswordInput(attrs={'placeholder': 'Enter password','autocomplete': 'new-password'})
    )
    password2 = forms.CharField(
        widget=forms.PasswordInput(attrs={'placeholder': 'Confirm password','autocomplete': 'new-password'})
    )

    def clean_username(self):
        username = self.cleaned_data.get('username').strip()
        if not username:
            raise ValidationError("Username cannot be empty")
        
        if User.objects.filter(username__iexact=username).exists():
            raise ValidationError("Username already taken")
            
        return username

    def clean_email(self):
        email = self.cleaned_data.get('email').strip()
        if not email:
            raise ValidationError("Email cannot be empty")
            
        if User.objects.filter(email__iexact=email).exists():
            raise ValidationError("Email already registered")
            
        return email

    def clean(self):
        cleaned_data = super().clean()
        password1 = cleaned_data.get("password1")
        password2 = cleaned_data.get("password2")

        if password1 and password2 and password1 != password2:
            self.add_error('password2', "Passwords don't match")
            
        return cleaned_data