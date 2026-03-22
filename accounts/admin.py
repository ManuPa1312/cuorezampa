from django.contrib import admin
from .models import UserProfile


@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ['user', 'phone', 'city', 'country', 'created_at']
    list_filter = ['country', 'created_at']
    search_fields = ['user__username', 'user__email', 'phone', 'city']
    readonly_fields = ['created_at', 'updated_at']
    
    fieldsets = (
        ('Utente', {
            'fields': ('user',)
        }),
        ('Informazioni di Contatto', {
            'fields': ('phone', 'address', 'city', 'postal_code', 'country')
        }),
        ('Date', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
