from rest_framework import serializers
from .models import Wedding
from apps.locations.serializers import CityLightSerializer


class WeddingListSerializer(serializers.ModelSerializer):
    city = CityLightSerializer(read_only=True)

    class Meta:
        model = Wedding
        fields = [
            'id', 'title', 'slug', 'bride_name', 'groom_name',
            'wedding_date', 'venue_name', 'city', 'cover_image',
            'is_featured', 'status', 'created_at',
        ]


class WeddingDetailSerializer(serializers.ModelSerializer):
    city = CityLightSerializer(read_only=True)
    city_id = serializers.UUIDField(write_only=True, required=False, allow_null=True)

    class Meta:
        model = Wedding
        fields = [
            'id', 'title', 'slug', 'bride_name', 'groom_name',
            'wedding_date', 'venue_name', 'city', 'city_id',
            'cover_image', 'description', 'status', 'is_featured',
            'created_at', 'updated_at',
        ]
        read_only_fields = ['id', 'slug', 'created_at', 'updated_at']

    def validate_slug(self, value):
        return value.lower().strip()
