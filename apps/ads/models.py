from django.db import models
from apps.core.models import BaseModel
from apps.locations.models import City


def ad_photo_upload_path(instance, filename):
    return f'ads/{instance.id}/photos/{filename}'


class MangalaAd(BaseModel):
    class Gender(models.TextChoices):
        MALE = 'male', 'Male'
        FEMALE = 'female', 'Female'

    class Religion(models.TextChoices):
        BUDDHIST = 'buddhist', 'Buddhist'
        CHRISTIAN = 'christian', 'Christian'
        HINDU = 'hindu', 'Hindu'
        MUSLIM = 'muslim', 'Muslim'
        OTHER = 'other', 'Other'

    class Status(models.TextChoices):
        ACTIVE = 'active', 'Active'
        PENDING = 'pending', 'Pending Review'
        CLOSED = 'closed', 'Closed'
        EXPIRED = 'expired', 'Expired'

    class CasteGroup(models.TextChoices):
        GOVIGAMA = 'govigama', 'Govigama'
        KARAVA = 'karava', 'Karava'
        SALAGAMA = 'salagama', 'Salagama'
        DURAWA = 'durawa', 'Durawa'
        BATHGAMA = 'bathgama', 'Bathgama'
        OTHER = 'other', 'Other'
        NOT_SPECIFIED = 'not_specified', 'Not Specified'

    # Personal details
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100, blank=True)
    age = models.PositiveSmallIntegerField()
    gender = models.CharField(max_length=10, choices=Gender.choices)
    religion = models.CharField(max_length=20, choices=Religion.choices)
    caste = models.CharField(max_length=30, choices=CasteGroup.choices, default=CasteGroup.NOT_SPECIFIED)
    nationality = models.CharField(max_length=100, default='Sri Lankan')
    height_cm = models.PositiveSmallIntegerField(null=True, blank=True)

    # Professional
    education = models.CharField(max_length=255, blank=True)
    profession = models.CharField(max_length=255, blank=True)
    monthly_income = models.PositiveIntegerField(null=True, blank=True, help_text='Monthly income in LKR')

    # Location
    city = models.ForeignKey(City, on_delete=models.SET_NULL, null=True, blank=True, related_name='mangala_ads')

    # Description
    description = models.TextField(blank=True)
    partner_expectations = models.TextField(blank=True)

    # Contact (private — not exposed in public serializers)
    contact_name = models.CharField(max_length=150)
    contact_phone = models.CharField(max_length=20)
    contact_email = models.EmailField(blank=True)

    # Meta
    status = models.CharField(max_length=20, choices=Status.choices, default=Status.PENDING)
    is_premium = models.BooleanField(default=False)
    views_count = models.PositiveIntegerField(default=0)
    expires_at = models.DateTimeField(null=True, blank=True)

    class Meta(BaseModel.Meta):
        verbose_name = 'Mangala Ad'
        verbose_name_plural = 'Mangala Ads'
        indexes = [
            models.Index(fields=['status', 'gender']),
            models.Index(fields=['religion', 'caste']),
            models.Index(fields=['is_premium', 'status']),
        ]

    def __str__(self):
        return f'{self.first_name} ({self.gender}, {self.age})'


class AdPhoto(BaseModel):
    ad = models.ForeignKey(MangalaAd, on_delete=models.CASCADE, related_name='photos')
    image = models.ImageField(upload_to=ad_photo_upload_path)
    is_primary = models.BooleanField(default=False)
    order = models.PositiveSmallIntegerField(default=0)

    class Meta(BaseModel.Meta):
        ordering = ['order', 'created_at']

    def __str__(self):
        return f'Photo for {self.ad}'
