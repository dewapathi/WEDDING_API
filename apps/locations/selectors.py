from django.db.models import QuerySet
from .models import Province, District, City


def get_all_provinces() -> QuerySet:
    return Province.objects.all().order_by('name')


def get_districts_by_province(province_id) -> QuerySet:
    return District.objects.filter(province_id=province_id).select_related('province')


def get_cities_by_district(district_id) -> QuerySet:
    return City.objects.filter(district_id=district_id).select_related('district__province')


def get_all_cities() -> QuerySet:
    return City.objects.select_related('district__province').order_by('name')
