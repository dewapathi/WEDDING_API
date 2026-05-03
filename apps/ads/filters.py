import django_filters
from .models import MangalaAd


class MangalaAdFilter(django_filters.FilterSet):
    age_min = django_filters.NumberFilter(field_name='age', lookup_expr='gte')
    age_max = django_filters.NumberFilter(field_name='age', lookup_expr='lte')
    height_min = django_filters.NumberFilter(field_name='height_cm', lookup_expr='gte')
    city = django_filters.UUIDFilter(field_name='city__id')
    province = django_filters.UUIDFilter(field_name='city__district__province__id')

    class Meta:
        model = MangalaAd
        fields = ['gender', 'religion', 'caste', 'is_premium', 'age_min', 'age_max']
