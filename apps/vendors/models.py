from django.db import models
from apps.core.models import BaseModel
from apps.locations.models import City


def vendor_logo_upload_path(instance, filename):
    return f'vendors/{instance.slug}/logo/{filename}'


def vendor_cover_upload_path(instance, filename):
    return f'vendors/{instance.slug}/cover/{filename}'


class VendorCategory(BaseModel):
    name = models.CharField(max_length=100, unique=True)
    slug = models.SlugField(max_length=120, unique=True)
    description = models.TextField(blank=True)
    icon = models.CharField(max_length=100, blank=True, help_text='Icon class or identifier')
    is_active = models.BooleanField(default=True)
    order = models.PositiveSmallIntegerField(default=0)

    class Meta(BaseModel.Meta):
        verbose_name_plural = 'Vendor Categories'
        ordering = ['order', 'name']

    def __str__(self):
        return self.name


class Vendor(BaseModel):
    class Status(models.TextChoices):
        ACTIVE = 'active', 'Active'
        PENDING = 'pending', 'Pending Review'
        SUSPENDED = 'suspended', 'Suspended'

    category = models.ForeignKey(VendorCategory, on_delete=models.SET_NULL, null=True, related_name='vendors')
    name = models.CharField(max_length=255)
    slug = models.SlugField(max_length=300, unique=True)
    tagline = models.CharField(max_length=255, blank=True)
    description = models.TextField(blank=True)

    logo = models.ImageField(upload_to=vendor_logo_upload_path, null=True, blank=True)
    cover_image = models.ImageField(upload_to=vendor_cover_upload_path, null=True, blank=True)

    city = models.ForeignKey(City, on_delete=models.SET_NULL, null=True, blank=True, related_name='vendors')
    address = models.TextField(blank=True)

    phone = models.CharField(max_length=20, blank=True)
    email = models.EmailField(blank=True)
    website = models.URLField(blank=True)
    facebook_url = models.URLField(blank=True)
    instagram_url = models.URLField(blank=True)

    status = models.CharField(max_length=20, choices=Status.choices, default=Status.PENDING)
    is_featured = models.BooleanField(default=False)
    is_verified = models.BooleanField(default=False)
    views_count = models.PositiveIntegerField(default=0)

    # Pricing hints (full packages model comes later)
    price_from = models.DecimalField(max_digits=12, decimal_places=2, null=True, blank=True)
    price_currency = models.CharField(max_length=5, default='LKR')

    class Meta(BaseModel.Meta):
        indexes = [
            models.Index(fields=['status', 'category']),
            models.Index(fields=['is_featured', 'status']),
            models.Index(fields=['city']),
        ]

    def __str__(self):
        return self.name


class VendorPhoto(BaseModel):
    vendor = models.ForeignKey(Vendor, on_delete=models.CASCADE, related_name='photos')
    image = models.ImageField(upload_to='vendors/photos/')
    caption = models.CharField(max_length=255, blank=True)
    order = models.PositiveSmallIntegerField(default=0)

    class Meta(BaseModel.Meta):
        ordering = ['order', 'created_at']
