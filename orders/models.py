from django.db import models
from django.contrib.auth.models import User
from django.core.validators import MinValueValidator
from shop.models import Product


class Order(models.Model):
    """
    Ordine con informazioni di fatturazione e spedizione
    """
    STATUS_CHOICES = [
        ('pending', 'In Attesa'),
        ('processing', 'In Elaborazione'),
        ('shipped', 'Spedito'),
        ('delivered', 'Consegnato'),
        ('cancelled', 'Cancellato'),
    ]
    
    PAYMENT_STATUS_CHOICES = [
        ('pending', 'In Attesa'),
        ('completed', 'Completato'),
        ('failed', 'Fallito'),
        ('refunded', 'Rimborsato'),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='orders')
    
    # Informazioni di contatto
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=20)
    
    # Indirizzo di spedizione
    address = models.CharField(max_length=250)
    city = models.CharField(max_length=100)
    postal_code = models.CharField(max_length=20)
    country = models.CharField(max_length=100, default='Italia')
    
    # Note opzionali e immagine
    notes = models.TextField(blank=True, help_text='Eventuali note o richieste speciali')
    attachment = models.ImageField(upload_to='orders/attachments/', blank=True, null=True, 
                                   help_text='Foto o immagine di riferimento (opzionale)')
    
    # Status e pagamento
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    payment_status = models.CharField(max_length=20, choices=PAYMENT_STATUS_CHOICES, default='pending')
    payment_method = models.CharField(max_length=50, blank=True)
    payment_id = models.CharField(max_length=200, blank=True)
    
    # Totali
    total = models.DecimalField(max_digits=10, decimal_places=2, validators=[MinValueValidator(0)])
    
    # Date
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    paid_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        ordering = ['-created_at']
        verbose_name = 'Ordine'
        verbose_name_plural = 'Ordini'
        indexes = [
            models.Index(fields=['-created_at']),
            models.Index(fields=['status']),
            models.Index(fields=['payment_status']),
        ]

    def __str__(self):
        return f'Ordine {self.id} - {self.user.username}'

    def get_total_cost(self):
        """Calcola il costo totale dell'ordine"""
        return sum(item.get_cost() for item in self.items.all())

    @property
    def full_name(self):
        return f'{self.first_name} {self.last_name}'

    @property
    def full_address(self):
        return f'{self.address}, {self.city} {self.postal_code}, {self.country}'


class OrderItem(models.Model):
    """
    Articoli in un ordine con personalizzazione e varianti
    Salva prezzo e nome al momento dell'ordine per storico accurato
    """
    order = models.ForeignKey(Order, related_name='items', on_delete=models.CASCADE)
    product = models.ForeignKey(Product, related_name='order_items', on_delete=models.PROTECT)
    price = models.DecimalField(max_digits=10, decimal_places=2, validators=[MinValueValidator(0)])
    quantity = models.PositiveIntegerField(default=1, validators=[MinValueValidator(1)])
    
    # Salva il nome del prodotto al momento dell'ordine
    product_name = models.CharField(max_length=200)
    
    # Campi personalizzazione
    personalization_image = models.ImageField(upload_to='personalizations/', blank=True, null=True, verbose_name='Immagine personalizzazione')
    personalization_notes = models.TextField(blank=True, verbose_name='Note personalizzazione')
    
    # Campi varianti
    size = models.CharField(max_length=10, blank=True, verbose_name='Taglia')
    color = models.CharField(max_length=20, blank=True, verbose_name='Colore')

    class Meta:
        verbose_name = 'Articolo Ordine'
        verbose_name_plural = 'Articoli Ordine'

    def __str__(self):
        variants = []
        if self.size:
            variants.append(f'Taglia {self.size}')
        if self.color:
            variants.append(f'Colore {self.color}')
        variant_text = f' ({", ".join(variants)})' if variants else ''
        return f'{self.quantity}x {self.product_name}{variant_text}'

    def get_cost(self):
        """Calcola il costo totale dell'articolo"""
        return self.price * self.quantity

    def save(self, *args, **kwargs):
        """Salva il nome del prodotto se non già presente"""
        if not self.product_name:
            self.product_name = self.product.name
        super().save(*args, **kwargs)
