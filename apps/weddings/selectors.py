from django.db.models import QuerySet
from .models import Wedding


def get_published_weddings() -> QuerySet:
    return (
        Wedding.objects
        .filter(status=Wedding.Status.PUBLISHED)
        .select_related('city__district__province')
        .order_by('-wedding_date')
    )


def get_featured_weddings() -> QuerySet:
    return get_published_weddings().filter(is_featured=True)


def get_wedding_by_slug(slug: str) -> Wedding:
    return (
        Wedding.objects
        .select_related('city__district__province')
        .get(slug=slug, status=Wedding.Status.PUBLISHED)
    )
