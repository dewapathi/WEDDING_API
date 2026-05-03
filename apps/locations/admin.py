from django.contrib import admin
from .models import Province, District, City


@admin.register(Province)
class ProvinceAdmin(admin.ModelAdmin):
    list_display = ['name', 'slug']
    prepopulated_fields = {'slug': ('name',)}


@admin.register(District)
class DistrictAdmin(admin.ModelAdmin):
    list_display = ['name', 'province', 'slug']
    list_filter = ['province']
    prepopulated_fields = {'slug': ('name',)}


@admin.register(City)
class CityAdmin(admin.ModelAdmin):
    list_display = ['name', 'district', 'slug']
    list_filter = ['district__province', 'district']
    search_fields = ['name']
    prepopulated_fields = {'slug': ('name',)}
