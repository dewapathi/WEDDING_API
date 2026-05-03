from rest_framework import serializers
from .models import MangalaAd, AdPhoto
from apps.locations.serializers import CityLightSerializer


class AdPhotoSerializer(serializers.ModelSerializer):
    class Meta:
        model = AdPhoto
        fields = ['id', 'image', 'is_primary', 'order']


class MangalaAdListSerializer(serializers.ModelSerializer):
    city = CityLightSerializer(read_only=True)
    primary_photo = serializers.SerializerMethodField()

    class Meta:
        model = MangalaAd
        fields = [
            'id', 'first_name', 'age', 'gender', 'religion', 'caste',
            'nationality', 'height_cm', 'education', 'profession',
            'city', 'status', 'is_premium', 'views_count', 'primary_photo',
            'created_at',
        ]

    def get_primary_photo(self, obj):
        photo = obj.photos.filter(is_primary=True).first() or obj.photos.first()
        if photo:
            return AdPhotoSerializer(photo, context=self.context).data
        return None


class MangalaAdDetailSerializer(serializers.ModelSerializer):
    city = CityLightSerializer(read_only=True)
    city_id = serializers.UUIDField(write_only=True, required=False, allow_null=True)
    photos = AdPhotoSerializer(many=True, read_only=True)

    class Meta:
        model = MangalaAd
        exclude = ['contact_phone', 'contact_email', 'contact_name', 'admin_note']
        read_only_fields = ['id', 'views_count', 'status', 'created_at', 'updated_at']


class MangalaAdCreateSerializer(serializers.ModelSerializer):
    city_id = serializers.UUIDField(required=False, allow_null=True)

    class Meta:
        model = MangalaAd
        exclude = ['status', 'is_premium', 'views_count', 'admin_note']
        read_only_fields = ['id', 'created_at', 'updated_at']
