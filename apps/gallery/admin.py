from django.contrib import admin
from .models import GalleryAlbum, GalleryImage


class GalleryImageInline(admin.TabularInline):
    model = GalleryImage
    extra = 1
    fields = ['image', 'caption', 'alt_text', 'order']


@admin.register(GalleryAlbum)
class GalleryAlbumAdmin(admin.ModelAdmin):
    list_display = ['title', 'slug', 'is_public', 'created_at']
    prepopulated_fields = {'slug': ('title',)}
    inlines = [GalleryImageInline]
