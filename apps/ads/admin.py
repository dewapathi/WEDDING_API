from django.contrib import admin
from .models import MangalaAd, AdPhoto


class AdPhotoInline(admin.TabularInline):
    model = AdPhoto
    extra = 1
    fields = ['image', 'is_primary', 'order']


@admin.register(MangalaAd)
class MangalaAdAdmin(admin.ModelAdmin):
    list_display = ['first_name', 'age', 'gender', 'religion', 'city', 'status', 'is_premium', 'views_count']
    list_filter = ['status', 'gender', 'religion', 'caste', 'is_premium']
    search_fields = ['first_name', 'contact_email', 'contact_phone']
    readonly_fields = ['views_count', 'created_at', 'updated_at']
    inlines = [AdPhotoInline]
    fieldsets = (
        ('Personal', {'fields': ('first_name', 'last_name', 'age', 'gender', 'religion', 'caste', 'nationality', 'height_cm')}),
        ('Professional', {'fields': ('education', 'profession', 'monthly_income')}),
        ('Location', {'fields': ('city',)}),
        ('Description', {'fields': ('description', 'partner_expectations')}),
        ('Contact (Private)', {'fields': ('contact_name', 'contact_phone', 'contact_email'), 'classes': ('collapse',)}),
        ('Status', {'fields': ('status', 'is_premium', 'expires_at', 'views_count')}),
        ('Timestamps', {'fields': ('created_at', 'updated_at'), 'classes': ('collapse',)}),
    )
