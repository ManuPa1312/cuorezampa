from django.contrib import admin
from .models import Review


@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ['product', 'user', 'rating', 'title', 'approved', 'created_at']
    list_filter = ['approved', 'rating', 'created_at']
    search_fields = ['product__name', 'user__username', 'title', 'comment']
    list_editable = ['approved']
    readonly_fields = ['created_at', 'updated_at']
    
    fieldsets = (
        ('Recensione', {
            'fields': ('product', 'user', 'rating', 'title', 'comment')
        }),
        ('Moderazione', {
            'fields': ('approved',)
        }),
        ('Date', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    
    actions = ['approve_reviews', 'disapprove_reviews']
    
    def approve_reviews(self, request, queryset):
        updated = queryset.update(approved=True)
        self.message_user(request, f'{updated} recensioni approvate.')
    approve_reviews.short_description = 'Approva recensioni selezionate'
    
    def disapprove_reviews(self, request, queryset):
        updated = queryset.update(approved=False)
        self.message_user(request, f'{updated} recensioni disapprovate.')
    disapprove_reviews.short_description = 'Disapprova recensioni selezionate'
