from rest_framework import serializers
from .models import GalleryAlbum, GalleryImage


class GalleryImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = GalleryImage
        fields = ['id', 'image', 'caption', 'alt_text', 'order']


class GalleryAlbumListSerializer(serializers.ModelSerializer):
    image_count = serializers.IntegerField(source='images.count', read_only=True)

    class Meta:
        model = GalleryAlbum
        fields = ['id', 'title', 'slug', 'description', 'cover_image', 'image_count', 'is_public']


class GalleryAlbumDetailSerializer(serializers.ModelSerializer):
    images = GalleryImageSerializer(many=True, read_only=True)

    class Meta:
        model = GalleryAlbum
        fields = ['id', 'title', 'slug', 'description', 'cover_image', 'images', 'is_public', 'created_at']
