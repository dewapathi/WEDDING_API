from django.db import models
from django.contrib.contenttypes.fields import GenericForeignKey
from django.contrib.contenttypes.models import ContentType
from apps.core.models import BaseModel


def gallery_image_upload_path(instance, filename):
    return f'gallery/{instance.album.slug}/{filename}'


class GalleryAlbum(BaseModel):
    title = models.CharField(max_length=255)
    slug = models.SlugField(max_length=300, unique=True)
    description = models.TextField(blank=True)
    is_public = models.BooleanField(default=True)
    cover_image = models.ForeignKey(
        'GalleryImage',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='+',
    )

    # Generic relation so albums can belong to a Wedding, Vendor, etc.
    content_type = models.ForeignKey(ContentType, on_delete=models.SET_NULL, null=True, blank=True)
    object_id = models.UUIDField(null=True, blank=True)
    owner = GenericForeignKey('content_type', 'object_id')

    class Meta(BaseModel.Meta):
        verbose_name = 'Gallery Album'

    def __str__(self):
        return self.title


class GalleryImage(BaseModel):
    album = models.ForeignKey(GalleryAlbum, on_delete=models.CASCADE, related_name='images')
    image = models.ImageField(upload_to=gallery_image_upload_path)
    caption = models.CharField(max_length=255, blank=True)
    alt_text = models.CharField(max_length=255, blank=True)
    order = models.PositiveSmallIntegerField(default=0)

    class Meta(BaseModel.Meta):
        ordering = ['order', 'created_at']

    def __str__(self):
        return f'{self.album.title} — image {self.order}'
