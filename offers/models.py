from django.db import models
from django.contrib.auth.models import User
from django.core.validators import MinValueValidator
from shop.models import Product


class Offer(models.Model):
    """
    Offerta fatta da un utente per un prodotto
    """
    STATUS_CHOICES = [
        ('pending', 'In Attesa'),
        ('accepted', 'Accettata'),
        ('rejected', 'Rifiutata'),
        ('expired', 'Scaduta'),
    ]
    
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='offers')
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='offers')
    
    offered_price = models.DecimalField(
        max_digits=10, 
        decimal_places=2,
        validators=[MinValueValidator(0.01)],
        help_text='Prezzo offerto'
    )
    message = models.TextField(blank=True, help_text='Messaggio opzionale con la tua offerta')
    
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    admin_response = models.TextField(blank=True, help_text='Risposta dell\'amministratore')
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    expires_at = models.DateTimeField(null=True, blank=True)
    
    class Meta:
        ordering = ['-created_at']
        verbose_name = 'Offerta'
        verbose_name_plural = 'Offerte'
        indexes = [
            models.Index(fields=['-created_at']),
            models.Index(fields=['status']),
        ]
    
    def __str__(self):
        return f'Offerta di {self.user.username} per {self.product.name} - €{self.offered_price}'
    
    @property
    def discount_percentage(self):
        """Calcola la percentuale di sconto rispetto al prezzo originale"""
        if self.product.price > 0:
            discount = ((self.product.price - self.offered_price) / self.product.price) * 100
            return round(discount, 1)
        return 0
    
    @property
    def is_valid(self):
        """Verifica se l'offerta è ancora valida"""
        return self.status == 'pending'
