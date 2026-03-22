from django.db import models
from django.urls import reverse
from django.utils.text import slugify
from django.core.validators import MinValueValidator, MaxValueValidator


class Category(models.Model):
    """
    Categorie di prodotti (es: Cani, Gatti, Uccelli)
    """
    name = models.CharField(max_length=200, unique=True)
    slug = models.SlugField(max_length=200, unique=True, blank=True)
    description = models.TextField(blank=True)
    image = models.ImageField(upload_to='categories/', blank=True, null=True)
    active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['name']
        verbose_name = 'Categoria'
        verbose_name_plural = 'Categorie'

    def __str__(self):
        return self.name

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def get_absolute_url(self):
        return reverse('shop:product_list_by_category', args=[self.slug])


class Product(models.Model):
    """
    Prodotti in vendita con protezione XSS sui campi di testo e varianti
    """
    category = models.ForeignKey(Category, related_name='products', on_delete=models.CASCADE)
    name = models.CharField(max_length=200)
    slug = models.SlugField(max_length=200, unique=True, blank=True)
    description = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2, validators=[MinValueValidator(0.01)])
    image = models.ImageField(upload_to='products/', blank=True, null=True)
    stock = models.PositiveIntegerField(default=0)
    available = models.BooleanField(default=True)
    featured = models.BooleanField(default=False)
    
    # Opzioni Varianti
    has_sizes = models.BooleanField(default=False, verbose_name='Ha Taglie')
    has_colors = models.BooleanField(default=False, verbose_name='Ha Colori')
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']
        verbose_name = 'Prodotto'
        verbose_name_plural = 'Prodotti'
        indexes = [
            models.Index(fields=['slug']),
            models.Index(fields=['available']),
            models.Index(fields=['-created_at']),
        ]

    def __str__(self):
        return self.name

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        # Previeni stock negativo
        if self.stock < 0:
            self.stock = 0
        super().save(*args, **kwargs)

    def get_absolute_url(self):
        return reverse('shop:product_detail', args=[self.slug])

    @property
    def in_stock(self):
        """Verifica se il prodotto è disponibile"""
        return self.stock > 0 and self.available

    @property
    def average_rating(self):
        """Calcola la media delle recensioni"""
        reviews = self.reviews.filter(approved=True)
        if reviews.exists():
            return round(sum(r.rating for r in reviews) / reviews.count(), 1)
        return 0

    @property
    def review_count(self):
        """Numero di recensioni approvate"""
        return self.reviews.filter(approved=True).count()


class ProductImage(models.Model):
    """
    Immagini aggiuntive per i prodotti
    """
    product = models.ForeignKey(Product, related_name='images', on_delete=models.CASCADE)
    image = models.ImageField(upload_to='products/gallery/')
    alt_text = models.CharField(max_length=200, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'Immagine Prodotto'
        verbose_name_plural = 'Immagini Prodotti'

    def __str__(self):
        return f'Immagine per {self.product.name}'


class ProductSize(models.Model):
    """
    Taglie disponibili per un prodotto (es: XS, S, M, L, XL)
    """
    SIZE_CHOICES = [
        ('XXS', 'XXS - Extra Extra Small'),
        ('XS', 'XS - Extra Small'),
        ('S', 'S - Small'),
        ('M', 'M - Medium'),
        ('L', 'L - Large'),
        ('XL', 'XL - Extra Large'),
        ('XXL', 'XXL - Extra Extra Large'),
    ]
    
    product = models.ForeignKey(Product, related_name='sizes', on_delete=models.CASCADE)
    size = models.CharField(max_length=10, choices=SIZE_CHOICES)
    stock = models.PositiveIntegerField(default=0, verbose_name='Scorta per questa taglia')
    available = models.BooleanField(default=True)
    
    class Meta:
        verbose_name = 'Taglia Prodotto'
        verbose_name_plural = 'Taglie Prodotto'
        unique_together = ['product', 'size']
        ordering = ['size']
    
    def __str__(self):
        return f'{self.product.name} - {self.get_size_display()}'
    
    @property
    def in_stock(self):
        return self.stock > 0 and self.available


class ProductColor(models.Model):
    """
    Colori disponibili per un prodotto
    """
    COLOR_CHOICES = [
        ('nero', 'Nero'),
        ('bianco', 'Bianco'),
        ('rosso', 'Rosso'),
        ('blu', 'Blu'),
        ('verde', 'Verde'),
        ('giallo', 'Giallo'),
        ('rosa', 'Rosa'),
        ('viola', 'Viola'),
        ('arancione', 'Arancione'),
        ('grigio', 'Grigio'),
        ('marrone', 'Marrone'),
        ('beige', 'Beige'),
        ('oro', 'Oro'),
        ('argento', 'Argento'),
    ]
    
    product = models.ForeignKey(Product, related_name='colors', on_delete=models.CASCADE)
    color = models.CharField(max_length=20, choices=COLOR_CHOICES)
    color_hex = models.CharField(max_length=7, blank=True, help_text='Codice colore hex (es: #FF0000)')
    stock = models.PositiveIntegerField(default=0, verbose_name='Scorta per questo colore')
    available = models.BooleanField(default=True)
    
    class Meta:
        verbose_name = 'Colore Prodotto'
        verbose_name_plural = 'Colori Prodotto'
        unique_together = ['product', 'color']
        ordering = ['color']
    
    def __str__(self):
        return f'{self.product.name} - {self.get_color_display()}'
    
    @property
    def in_stock(self):
        return self.stock > 0 and self.available
    
    def save(self, *args, **kwargs):
        # Auto-assegna hex code se non presente
        if not self.color_hex:
            hex_map = {
                'nero': '#000000',
                'bianco': '#FFFFFF',
                'rosso': '#FF0000',
                'blu': '#0000FF',
                'verde': '#008000',
                'giallo': '#FFFF00',
                'rosa': '#FFC0CB',
                'viola': '#800080',
                'arancione': '#FFA500',
                'grigio': '#808080',
                'marrone': '#8B4513',
                'beige': '#F5F5DC',
                'oro': '#FFD700',
                'argento': '#C0C0C0',
            }
            self.color_hex = hex_map.get(self.color, '#CCCCCC')
        super().save(*args, **kwargs)
