from django import forms
from .models import Offer


class OfferForm(forms.ModelForm):
    """
    Form per creare un'offerta
    """
    class Meta:
        model = Offer
        fields = ['offered_price', 'message']
        widgets = {
            'offered_price': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'Es: 15.00',
                'step': '0.01',
                'min': '0.01'
            }),
            'message': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3,
                'placeholder': 'Messaggio opzionale per motivare la tua offerta...'
            }),
        }
        labels = {
            'offered_price': 'La tua offerta (€)',
            'message': 'Messaggio (opzionale)',
        }
    
    def __init__(self, *args, product=None, **kwargs):
        super().__init__(*args, **kwargs)
        self.product = product
        
        if product:
            # Imposta suggerimento prezzo minimo
            min_price = product.price * 0.5  # Min 50% del prezzo originale
            self.fields['offered_price'].widget.attrs['min'] = str(min_price)
            self.fields['offered_price'].help_text = f'Prezzo originale: €{product.price} - Offerta minima: €{min_price:.2f}'
    
    def clean_offered_price(self):
        """Validazione prezzo offerto"""
        offered_price = self.cleaned_data.get('offered_price')
        
        if not offered_price or offered_price <= 0:
            raise forms.ValidationError('Inserisci un prezzo valido.')
        
        if self.product:
            # Verifica che l'offerta non sia maggiore del prezzo di vendita
            if offered_price >= self.product.price:
                raise forms.ValidationError(
                    f'La tua offerta deve essere inferiore al prezzo di vendita (€{self.product.price})'
                )
            
            # Verifica offerta minima (50% del prezzo)
            min_price = self.product.price * 0.5
            if offered_price < min_price:
                raise forms.ValidationError(
                    f'L\'offerta minima accettata è €{min_price:.2f} (50% del prezzo di vendita)'
                )
        
        return offered_price
