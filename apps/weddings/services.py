from django.utils.text import slugify
from .models import Wedding


def create_wedding(*, data: dict) -> Wedding:
    slug_base = slugify(f"{data['bride_name']}-and-{data['groom_name']}-{data.get('wedding_date', '')}")
    slug = slug_base
    counter = 1
    while Wedding.objects.filter(slug=slug).exists():
        slug = f'{slug_base}-{counter}'
        counter += 1
    data['slug'] = slug
    return Wedding.objects.create(**data)


def update_wedding(*, instance: Wedding, data: dict) -> Wedding:
    for field, value in data.items():
        setattr(instance, field, value)
    instance.save()
    return instance
