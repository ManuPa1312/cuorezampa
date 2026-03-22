from django import forms
from .models import Review


class ReviewForm(forms.ModelForm):
    """
    Form per creare una recensione
    """
    RATING_CHOICES = [(i, f'{i} stella/e') for i in range(1, 6)]
    
    rating = forms.ChoiceField(
        choices=RATING_CHOICES,
        widget=forms.RadioSelect,
        label='Valutazione'
    )
    
    class Meta:
        model = Review
        fields = ['rating', 'title', 'comment']
        labels = {
            'title': 'Titolo',
            'comment': 'Recensione',
        }
        widgets = {
            'title': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Riassumi la tua esperienza'
            }),
            'comment': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 5,
                'placeholder': 'Scrivi la tua recensione...'
            }),
        }

    def clean_comment(self):
        """Validazione e sanitizzazione del commento"""
        comment = self.cleaned_data.get('comment')
        
        # Previeni commenti troppo corti
        if len(comment.strip()) < 10:
            raise forms.ValidationError('La recensione deve contenere almeno 10 caratteri.')
        
        # Previeni spam (commenti ripetitivi)
        words = comment.lower().split()
        if len(set(words)) < len(words) / 3:
            raise forms.ValidationError('Il commento sembra essere spam.')
        
        return comment

    def clean_title(self):
        """Sanitizzazione titolo"""
        title = self.cleaned_data.get('title')
        
        if len(title.strip()) < 3:
            raise forms.ValidationError('Il titolo deve contenere almeno 3 caratteri.')
        
        return title
