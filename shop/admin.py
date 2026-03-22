from django.contrib import admin
from django.utils.html import format_html
from .models import Category, Product, ProductImage, ProductSize, ProductColor


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'slug', 'active', 'created_at']
    list_filter = ['active', 'created_at']
    search_fields = ['name', 'description']
    prepopulated_fields = {'slug': ('name',)}
    list_editable = ['active']


class ProductImageInline(admin.TabularInline):
    model = ProductImage
    extra = 1
    fields = ['image', 'alt_text']


class ProductSizeInline(admin.TabularInline):
    model = ProductSize
    extra = 0
    fields = ['size', 'stock', 'available']
    verbose_name = 'Taglia'
    verbose_name_plural = 'Taglie Disponibili'


class ProductColorInline(admin.TabularInline):
    model = ProductColor
    extra = 0
    fields = ['color', 'color_preview', 'stock', 'available']
    readonly_fields = ['color_preview']
    verbose_name = 'Colore'
    verbose_name_plural = 'Colori Disponibili'
    
    def color_preview(self, obj):
        if obj.color_hex:
            return format_html(
                '<div style="width: 30px; height: 30px; background-color: {}; border: 2px solid #ccc; border-radius: 5px;"></div>',
                obj.color_hex
            )
        return '-'
    color_preview.short_description = 'Anteprima'


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ['name', 'category', 'price', 'stock', 'has_variants', 'available', 'featured', 'created_at']
    list_filter = ['available', 'featured', 'has_sizes', 'has_colors', 'category', 'created_at']
    search_fields = ['name', 'description']
    prepopulated_fields = {'slug': ('name',)}
    list_editable = ['price', 'stock', 'available', 'featured']
    inlines = [ProductImageInline, ProductSizeInline, ProductColorInline]
    
    fieldsets = (
        ('Informazioni Prodotto', {
            'fields': ('category', 'name', 'slug', 'description')
        }),
        ('Prezzo e Disponibilità', {
            'fields': ('price', 'stock', 'available', 'featured')
        }),
        ('Opzioni Varianti', {
            'fields': ('has_sizes', 'has_colors'),
            'description': 'Abilita taglie e/o colori per questo prodotto. Dopo aver salvato, aggiungi le varianti nelle sezioni qui sotto.'
        }),
        ('Immagine', {
            'fields': ('image',)
        }),
    )
    
    def has_variants(self, obj):
        variants = []
        if obj.has_sizes:
            variants.append(f'Taglie ({obj.sizes.count()})')
        if obj.has_colors:
            variants.append(f'Colori ({obj.colors.count()})')
        return ', '.join(variants) if variants else '-'
    has_variants.short_description = 'Varianti'
    
    actions = ['make_available', 'make_unavailable', 'make_featured', 'enable_sizes', 'enable_colors']
    
    def make_available(self, request, queryset):
        updated = queryset.update(available=True)
        self.message_user(request, f'{updated} prodotti resi disponibili.')
    make_available.short_description = 'Rendi disponibili'
    
    def make_unavailable(self, request, queryset):
        updated = queryset.update(available=False)
        self.message_user(request, f'{updated} prodotti resi non disponibili.')
    make_unavailable.short_description = 'Rendi non disponibili'
    
    def make_featured(self, request, queryset):
        updated = queryset.update(featured=True)
        self.message_user(request, f'{updated} prodotti messi in evidenza.')
    make_featured.short_description = 'Metti in evidenza'
    
    def enable_sizes(self, request, queryset):
        updated = queryset.update(has_sizes=True)
        self.message_user(request, f'{updated} prodotti ora hanno le taglie abilitate.')
    enable_sizes.short_description = 'Abilita taglie'
    
    def enable_colors(self, request, queryset):
        updated = queryset.update(has_colors=True)
        self.message_user(request, f'{updated} prodotti ora hanno i colori abilitati.')
    enable_colors.short_description = 'Abilita colori'


@admin.register(ProductImage)
class ProductImageAdmin(admin.ModelAdmin):
    list_display = ['product', 'alt_text', 'created_at']
    list_filter = ['created_at']
    search_fields = ['product__name', 'alt_text']


@admin.register(ProductSize)
class ProductSizeAdmin(admin.ModelAdmin):
    list_display = ['product', 'size', 'stock', 'available']
    list_filter = ['size', 'available']
    search_fields = ['product__name']
    list_editable = ['stock', 'available']


@admin.register(ProductColor)
class ProductColorAdmin(admin.ModelAdmin):
    list_display = ['product', 'color', 'color_preview_display', 'stock', 'available']
    list_filter = ['color', 'available']
    search_fields = ['product__name']
    list_editable = ['stock', 'available']
    
    def color_preview_display(self, obj):
        return format_html(
            '<div style="display: inline-block; width: 20px; height: 20px; background-color: {}; border: 1px solid #999; border-radius: 3px; vertical-align: middle;"></div>',
            obj.color_hex
        )
    color_preview_display.short_description = 'Colore'
