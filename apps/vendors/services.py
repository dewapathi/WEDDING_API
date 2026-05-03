from django.utils.text import slugify
from .models import Vendor


def create_vendor(*, data: dict) -> Vendor:
    slug_base = slugify(data['name'])
    slug = slug_base
    counter = 1
    while Vendor.objects.filter(slug=slug).exists():
        slug = f'{slug_base}-{counter}'
        counter += 1
    data['slug'] = slug
    data['status'] = Vendor.Status.PENDING
    return Vendor.objects.create(**data)


def increment_vendor_views(*, vendor: Vendor) -> None:
    Vendor.objects.filter(pk=vendor.pk).update(views_count=vendor.views_count + 1)
