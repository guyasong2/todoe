from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth.models import User
from django import forms

class SignUpForm(UserCreationForm):
    email = forms.EmailField(required=True, widget=forms.EmailInput(attrs={'class': 'w-full p-2 border rounded','placeholder': 'Email'}))

    class Meta:
        model = User
        fields = ("first_name", "last_name", "username", "email", "password1", "password2")

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['first_name'].widget.attrs.update({'class': 'w-full p-2 border rounded', 'placeholder': 'first_name'})
        self.fields['last_name'].widget.attrs.update({'class': 'w-full p-2 border rounded', 'placeholder': 'last_name'})
        self.fields['username'].widget.attrs.update({'class': 'w-full p-2 border rounded', 'placeholder': 'Username'})
        self.fields['password1'].widget.attrs.update({'class': 'w-full p-2 border rounded', 'placeholder': 'Password'})
        self.fields['password2'].widget.attrs.update({'class': 'w-full p-2 border rounded', 'placeholder': 'Confirm Password'})

# class LoginForm(AuthenticationForm):
#     email = forms.EmailField(required=True, widget=forms.EmailInput(attrs={'class': 'w-full p-2 border rounded','placeholder': 'Email'}))
#     password = forms.CharField(required=True, widget=forms.PasswordInput(attrs={'class': 'w-full p-2 border rounded', 'placeholder': 'Password'}))