from django.db.models import QuerySet
from .models import MangalaAd


def get_active_ads() -> QuerySet:
    return (
        MangalaAd.objects
        .filter(status=MangalaAd.Status.ACTIVE)
        .select_related('city__district__province')
        .prefetch_related('photos')
        .order_by('-is_premium', '-created_at')
    )


def get_premium_ads() -> QuerySet:
    return get_active_ads().filter(is_premium=True)
