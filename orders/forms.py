from django import forms
from .models import Order


class OrderCreateForm(forms.ModelForm):
    """
    Form per creare un nuovo ordine con validazione
    """
    class Meta:
        model = Order
        fields = ['first_name', 'last_name', 'email', 'phone',
                  'address', 'city', 'postal_code', 'country', 'notes', 'attachment']
        widgets = {
            'address': forms.Textarea(attrs={'rows': 3}),
            'notes': forms.Textarea(attrs={'rows': 3, 'placeholder': 'Note aggiuntive, richieste speciali (opzionale)'}),
        }
        labels = {
            'attachment': 'Allega foto/immagine (opzionale)',
        }

    def __init__(self, *args, **kwargs):
        user = kwargs.pop('user', None)
        super().__init__(*args, **kwargs)
        
        # Pre-compila con dati utente se disponibili
        if user and user.is_authenticated:
            self.fields['first_name'].initial = user.first_name
            self.fields['last_name'].initial = user.last_name
            self.fields['email'].initial = user.email
            
            if hasattr(user, 'profile'):
                profile = user.profile
                self.fields['phone'].initial = profile.phone
                self.fields['address'].initial = profile.address
                self.fields['city'].initial = profile.city
                self.fields['postal_code'].initial = profile.postal_code
                self.fields['country'].initial = profile.country
        
        # Aggiungi classi CSS
        for field in self.fields:
            self.fields[field].widget.attrs['class'] = 'form-control'

    def clean_phone(self):
        """Validazione numero di telefono"""
        phone = self.cleaned_data.get('phone')
        if phone and len(phone) < 8:
            raise forms.ValidationError('Inserisci un numero di telefono valido.')
        return phone

    def clean_postal_code(self):
        """Validazione CAP"""
        postal_code = self.cleaned_data.get('postal_code')
        if postal_code and not postal_code.replace(' ', '').isalnum():
            raise forms.ValidationError('Inserisci un CAP valido.')
        return postal_code
