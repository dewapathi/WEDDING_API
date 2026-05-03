import django_filters
from .models import Wedding


class WeddingFilter(django_filters.FilterSet):
    wedding_date_after = django_filters.DateFilter(field_name='wedding_date', lookup_expr='gte')
    wedding_date_before = django_filters.DateFilter(field_name='wedding_date', lookup_expr='lte')
    city = django_filters.UUIDFilter(field_name='city__id')
    province = django_filters.UUIDFilter(field_name='city__district__province__id')

    class Meta:
        model = Wedding
        fields = ['status', 'is_featured', 'wedding_date_after', 'wedding_date_before']
