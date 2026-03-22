from django.contrib import admin
from django.utils.html import format_html
from .models import Order, OrderItem


class OrderItemInline(admin.TabularInline):
    model = OrderItem
    raw_id_fields = ['product']
    extra = 0
    readonly_fields = ['personalization_image_preview', 'personalization_notes', 'size', 'color']
    fields = ['product', 'product_name', 'price', 'quantity', 'size', 'color', 'personalization_image_preview', 'personalization_notes']
    
    def personalization_image_preview(self, obj):
        if obj.personalization_image:
            return format_html('<img src="{}" width="100" height="100" style="object-fit: cover;" />', obj.personalization_image.url)
        return '-'
    personalization_image_preview.short_description = 'Immagine personalizzazione'


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ['id', 'user', 'full_name', 'email', 'status', 
                    'payment_status', 'total', 'created_at']
    list_filter = ['status', 'payment_status', 'created_at']
    search_fields = ['id', 'user__username', 'email', 'first_name', 'last_name']
    inlines = [OrderItemInline]
    list_editable = ['status', 'payment_status']
    
    fieldsets = (
        ('Utente', {
            'fields': ('user',)
        }),
        ('Informazioni di Contatto', {
            'fields': ('first_name', 'last_name', 'email', 'phone')
        }),
        ('Indirizzo di Spedizione', {
            'fields': ('address', 'city', 'postal_code', 'country')
        }),
        ('Ordine', {
            'fields': ('status', 'payment_status', 'payment_method', 'payment_id', 'total', 'notes')
        }),
        ('Date', {
            'fields': ('created_at', 'updated_at', 'paid_at'),
            'classes': ('collapse',)
        }),
    )
    readonly_fields = ['created_at', 'updated_at']
    
    actions = ['mark_as_processing', 'mark_as_shipped', 'mark_as_delivered']
    
    def mark_as_processing(self, request, queryset):
        updated = queryset.update(status='processing')
        self.message_user(request, f'{updated} ordini segnati come "In Elaborazione".')
    mark_as_processing.short_description = 'Segna come "In Elaborazione"'
    
    def mark_as_shipped(self, request, queryset):
        updated = queryset.update(status='shipped')
        self.message_user(request, f'{updated} ordini segnati come "Spedito".')
    mark_as_shipped.short_description = 'Segna come "Spedito"'
    
    def mark_as_delivered(self, request, queryset):
        updated = queryset.update(status='delivered')
        self.message_user(request, f'{updated} ordini segnati come "Consegnato".')
    mark_as_delivered.short_description = 'Segna come "Consegnato"'


@admin.register(OrderItem)
class OrderItemAdmin(admin.ModelAdmin):
    list_display = ['order', 'product', 'product_name', 'price', 'quantity', 'get_cost', 'has_personalization']
    list_filter = ['order__created_at']
    search_fields = ['order__id', 'product__name', 'product_name']
    readonly_fields = ['personalization_image_preview']
    
    def get_cost(self, obj):
        return f'€{obj.get_cost():.2f}'
    get_cost.short_description = 'Totale'
    
    def has_personalization(self, obj):
        return bool(obj.personalization_image or obj.personalization_notes)
    has_personalization.boolean = True
    has_personalization.short_description = 'Personalizzato'
    
    def personalization_image_preview(self, obj):
        if obj.personalization_image:
            return format_html('<img src="{}" width="200" />', obj.personalization_image.url)
        return 'Nessuna immagine'
    personalization_image_preview.short_description = 'Anteprima personalizzazione'
