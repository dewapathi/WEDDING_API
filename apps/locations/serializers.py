from rest_framework import serializers
from .models import Province, District, City


class ProvinceSerializer(serializers.ModelSerializer):
    class Meta:
        model = Province
        fields = ['id', 'name', 'slug']


class DistrictSerializer(serializers.ModelSerializer):
    province = ProvinceSerializer(read_only=True)
    province_id = serializers.PrimaryKeyRelatedField(
        queryset=Province.objects.all(), source='province', write_only=True
    )

    class Meta:
        model = District
        fields = ['id', 'name', 'slug', 'province', 'province_id']


class CitySerializer(serializers.ModelSerializer):
    district = DistrictSerializer(read_only=True)
    district_id = serializers.PrimaryKeyRelatedField(
        queryset=District.objects.all(), source='district', write_only=True
    )

    class Meta:
        model = City
        fields = ['id', 'name', 'slug', 'district', 'district_id']


class CityLightSerializer(serializers.ModelSerializer):
    district_name = serializers.CharField(source='district.name', read_only=True)
    province_name = serializers.CharField(source='district.province.name', read_only=True)

    class Meta:
        model = City
        fields = ['id', 'name', 'slug', 'district_name', 'province_name']
