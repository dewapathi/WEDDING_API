from django.db import models
from apps.core.models import BaseModel
from apps.locations.models import City


def wedding_cover_upload_path(instance, filename):
    return f'weddings/{instance.slug}/cover/{filename}'


class Wedding(BaseModel):
    class Status(models.TextChoices):
        DRAFT = 'draft', 'Draft'
        PUBLISHED = 'published', 'Published'
        ARCHIVED = 'archived', 'Archived'

    title = models.CharField(max_length=255)
    slug = models.SlugField(max_length=300, unique=True)
    bride_name = models.CharField(max_length=150)
    groom_name = models.CharField(max_length=150)
    wedding_date = models.DateField()
    venue_name = models.CharField(max_length=255, blank=True)
    city = models.ForeignKey(City, on_delete=models.SET_NULL, null=True, blank=True, related_name='weddings')
    cover_image = models.ImageField(upload_to=wedding_cover_upload_path, null=True, blank=True)
    description = models.TextField(blank=True)
    status = models.CharField(max_length=20, choices=Status.choices, default=Status.DRAFT)
    is_featured = models.BooleanField(default=False)

    class Meta(BaseModel.Meta):
        indexes = [
            models.Index(fields=['status', 'wedding_date']),
            models.Index(fields=['is_featured']),
        ]

    def __str__(self):
        return f'{self.bride_name} & {self.groom_name} — {self.wedding_date}'
