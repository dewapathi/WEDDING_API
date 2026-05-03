from rest_framework import serializers
from .models import Vendor, VendorCategory, VendorPhoto
from apps.locations.serializers import CityLightSerializer


class VendorCategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = VendorCategory
        fields = ['id', 'name', 'slug', 'description', 'icon', 'order']


class VendorPhotoSerializer(serializers.ModelSerializer):
    class Meta:
        model = VendorPhoto
        fields = ['id', 'image', 'caption', 'order']


class VendorListSerializer(serializers.ModelSerializer):
    category = VendorCategorySerializer(read_only=True)
    city = CityLightSerializer(read_only=True)

    class Meta:
        model = Vendor
        fields = [
            'id', 'name', 'slug', 'tagline', 'logo', 'category',
            'city', 'is_featured', 'is_verified', 'price_from',
            'price_currency', 'views_count', 'status',
        ]


class VendorDetailSerializer(serializers.ModelSerializer):
    category = VendorCategorySerializer(read_only=True)
    city = CityLightSerializer(read_only=True)
    photos = VendorPhotoSerializer(many=True, read_only=True)

    class Meta:
        model = Vendor
        exclude = ['status']
        read_only_fields = ['id', 'slug', 'views_count', 'created_at', 'updated_at']
