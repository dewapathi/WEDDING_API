from django.db.models import QuerySet
from .models import Vendor, VendorCategory


def get_active_vendors() -> QuerySet:
    return (
        Vendor.objects
        .filter(status=Vendor.Status.ACTIVE)
        .select_related('category', 'city__district__province')
        .prefetch_related('photos')
        .order_by('-is_featured', '-is_verified', '-created_at')
    )


def get_vendors_by_category(category_slug: str) -> QuerySet:
    return get_active_vendors().filter(category__slug=category_slug)


def get_active_categories() -> QuerySet:
    return VendorCategory.objects.filter(is_active=True).order_by('order', 'name')
