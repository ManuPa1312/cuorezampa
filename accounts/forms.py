from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from .models import UserProfile


class UserRegisterForm(UserCreationForm):
    """Form di registrazione con validazione sicura"""
    email = forms.EmailField(required=True)
    first_name = forms.CharField(max_length=100, required=True)
    last_name = forms.CharField(max_length=100, required=True)

    class Meta:
        model = User
        fields = ['username', 'first_name', 'last_name', 'email', 'password1', 'password2']

    def clean_email(self):
        """Verifica che l'email non sia già in uso"""
        email = self.cleaned_data.get('email')
        if User.objects.filter(email=email).exists():
            raise forms.ValidationError('Questa email è già registrata.')
        return email

    def clean_username(self):
        """Verifica username e previene XSS"""
        username = self.cleaned_data.get('username')
        if '<' in username or '>' in username or '&' in username:
            raise forms.ValidationError('Username non valido.')
        return username


class UserUpdateForm(forms.ModelForm):
    """Form per aggiornare informazioni utente"""
    email = forms.EmailField(required=True)

    class Meta:
        model = User
        fields = ['username', 'first_name', 'last_name', 'email']


class ProfileUpdateForm(forms.ModelForm):
    """Form per aggiornare il profilo utente"""
    class Meta:
        model = UserProfile
        fields = ['phone', 'address', 'city', 'postal_code', 'country']
        widgets = {
            'address': forms.Textarea(attrs={'rows': 3}),
        }
