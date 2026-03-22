from django import forms


class CartAddProductForm(forms.Form):
    """
    Form per aggiungere prodotti al carrello con personalizzazione
    """
    quantity = forms.IntegerField(
        min_value=1,
        max_value=999,
        initial=1,
        label='Quantità',
        widget=forms.NumberInput(attrs={
            'class': 'form-control',
            'style': 'width: 100px;'
        })
    )
    override = forms.BooleanField(
        required=False,
        initial=False,
        widget=forms.HiddenInput
    )
    personalization_image = forms.ImageField(
        required=False,
        label='Immagine per personalizzazione',
        help_text='Carica un\'immagine se vuoi personalizzare il prodotto',
        widget=forms.FileInput(attrs={
            'class': 'form-control',
            'accept': 'image/*'
        })
    )
    personalization_notes = forms.CharField(
        required=False,
        label='Note personalizzazione',
        widget=forms.Textarea(attrs={
            'class': 'form-control',
            'rows': 3,
            'placeholder': 'Scrivi qui eventuali richieste di personalizzazione...'
        })
    )
