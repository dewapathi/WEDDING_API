from django.contrib import admin
from .models import Wedding


@admin.register(Wedding)
class WeddingAdmin(admin.ModelAdmin):
    list_display = ['title', 'bride_name', 'groom_name', 'wedding_date', 'status', 'is_featured']
    list_filter = ['status', 'is_featured', 'wedding_date']
    search_fields = ['bride_name', 'groom_name', 'venue_name', 'slug']
    prepopulated_fields = {'slug': ('bride_name', 'groom_name')}
    readonly_fields = ['created_at', 'updated_at']
    fieldsets = (
        ('Couple', {'fields': ('bride_name', 'groom_name', 'wedding_date', 'venue_name', 'city')}),
        ('Content', {'fields': ('title', 'slug', 'description', 'cover_image')}),
        ('Settings', {'fields': ('status', 'is_featured')}),
        ('Timestamps', {'fields': ('created_at', 'updated_at'), 'classes': ('collapse',)}),
    )
