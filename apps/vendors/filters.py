import django_filters
from .models import Vendor


class VendorFilter(django_filters.FilterSet):
    category = django_filters.CharFilter(field_name='category__slug', lookup_expr='exact')
    city = django_filters.UUIDFilter(field_name='city__id')
    province = django_filters.UUIDFilter(field_name='city__district__province__id')
    price_max = django_filters.NumberFilter(field_name='price_from', lookup_expr='lte')
    price_min = django_filters.NumberFilter(field_name='price_from', lookup_expr='gte')

    class Meta:
        model = Vendor
        fields = ['is_featured', 'is_verified', 'price_min', 'price_max']
