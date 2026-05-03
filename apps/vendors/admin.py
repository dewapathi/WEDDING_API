from django.contrib import admin
from .models import Vendor, VendorCategory, VendorPhoto


class VendorPhotoInline(admin.TabularInline):
    model = VendorPhoto
    extra = 1


@admin.register(VendorCategory)
class VendorCategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'slug', 'is_active', 'order']
    prepopulated_fields = {'slug': ('name',)}
    list_editable = ['is_active', 'order']


@admin.register(Vendor)
class VendorAdmin(admin.ModelAdmin):
    list_display = ['name', 'category', 'city', 'status', 'is_featured', 'is_verified', 'views_count']
    list_filter = ['status', 'category', 'is_featured', 'is_verified']
    search_fields = ['name', 'email', 'phone']
    prepopulated_fields = {'slug': ('name',)}
    readonly_fields = ['views_count', 'created_at', 'updated_at']
    inlines = [VendorPhotoInline]
    fieldsets = (
        ('Basic Info', {'fields': ('name', 'slug', 'category', 'tagline', 'description')}),
        ('Media', {'fields': ('logo', 'cover_image')}),
        ('Location & Contact', {'fields': ('city', 'address', 'phone', 'email', 'website', 'facebook_url', 'instagram_url')}),
        ('Pricing', {'fields': ('price_from', 'price_currency')}),
        ('Settings', {'fields': ('status', 'is_featured', 'is_verified', 'views_count')}),
        ('Timestamps', {'fields': ('created_at', 'updated_at'), 'classes': ('collapse',)}),
    )
