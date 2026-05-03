from django.db import models
from django.contrib.contenttypes.fields import GenericForeignKey
from django.contrib.contenttypes.models import ContentType
from apps.core.models import BaseModel


class Inquiry(BaseModel):
    class InquiryType(models.TextChoices):
        RSVP = 'rsvp', 'RSVP'
        VENDOR = 'vendor', 'Vendor Inquiry'
        AD = 'ad', 'Ad Response'
        GENERAL = 'general', 'General Contact'

    class Status(models.TextChoices):
        NEW = 'new', 'New'
        READ = 'read', 'Read'
        REPLIED = 'replied', 'Replied'
        ARCHIVED = 'archived', 'Archived'

    inquiry_type = models.CharField(max_length=20, choices=InquiryType.choices, default=InquiryType.GENERAL)
    status = models.CharField(max_length=20, choices=Status.choices, default=Status.NEW)

    # Who the inquiry is about (Vendor, Wedding, Ad — generic)
    content_type = models.ForeignKey(ContentType, on_delete=models.SET_NULL, null=True, blank=True)
    object_id = models.UUIDField(null=True, blank=True)
    subject_object = GenericForeignKey('content_type', 'object_id')

    # Sender info
    sender_name = models.CharField(max_length=150)
    sender_email = models.EmailField()
    sender_phone = models.CharField(max_length=20, blank=True)

    subject = models.CharField(max_length=255, blank=True)
    message = models.TextField()

    # RSVP-specific
    attending = models.BooleanField(null=True, blank=True)
    guest_count = models.PositiveSmallIntegerField(null=True, blank=True)

    # Internal note
    admin_note = models.TextField(blank=True)

    class Meta(BaseModel.Meta):
        verbose_name_plural = 'Inquiries'
        indexes = [
            models.Index(fields=['status', 'inquiry_type']),
            models.Index(fields=['sender_email']),
        ]

    def __str__(self):
        return f'{self.inquiry_type} from {self.sender_name} — {self.status}'
