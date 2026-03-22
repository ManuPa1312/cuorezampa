from django.contrib import admin
from .models import Offer


@admin.register(Offer)
class OfferAdmin(admin.ModelAdmin):
    list_display = ['product', 'user', 'offered_price', 'discount_percentage', 'status', 'created_at']
    list_filter = ['status', 'created_at']
    search_fields = ['product__name', 'user__username', 'user__email']
    list_editable = ['status']
    readonly_fields = ['created_at', 'updated_at', 'discount_percentage']
    
    fieldsets = (
        ('Offerta', {
            'fields': ('product', 'user', 'offered_price', 'message')
        }),
        ('Stato', {
            'fields': ('status', 'admin_response')
        }),
        ('Informazioni', {
            'fields': ('discount_percentage', 'created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    
    actions = ['accept_offers', 'reject_offers']
    
    def accept_offers(self, request, queryset):
        updated = queryset.update(status='accepted')
        self.message_user(request, f'{updated} offerte accettate.')
    accept_offers.short_description = 'Accetta offerte selezionate'
    
    def reject_offers(self, request, queryset):
        updated = queryset.update(status='rejected')
        self.message_user(request, f'{updated} offerte rifiutate.')
    reject_offers.short_description = 'Rifiuta offerte selezionate'
    
    def discount_percentage(self, obj):
        return f'{obj.discount_percentage}%'
    discount_percentage.short_description = 'Sconto %'
