from django.db import models
from django.contrib.auth.models import User
from django.core.validators import MinValueValidator, MaxValueValidator
from shop.models import Product


class Review(models.Model):
    """
    Recensioni prodotti con moderazione
    """
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='reviews')
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='reviews')
    rating = models.IntegerField(
        validators=[MinValueValidator(1), MaxValueValidator(5)],
        help_text='Valutazione da 1 a 5 stelle'
    )
    title = models.CharField(max_length=200)
    comment = models.TextField()
    approved = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']
        verbose_name = 'Recensione'
        verbose_name_plural = 'Recensioni'
        unique_together = ['product', 'user']  # Un utente può recensire un prodotto solo una volta
        indexes = [
            models.Index(fields=['-created_at']),
            models.Index(fields=['approved']),
        ]

    def __str__(self):
        return f'Recensione di {self.user.username} per {self.product.name}'

    @property
    def stars(self):
        """Restituisce le stelle come string per il template"""
        return '★' * self.rating + '☆' * (5 - self.rating)
