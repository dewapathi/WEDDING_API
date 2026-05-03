from django.contrib import admin
from .models import Inquiry


@admin.register(Inquiry)
class InquiryAdmin(admin.ModelAdmin):
    list_display = ['sender_name', 'sender_email', 'inquiry_type', 'status', 'created_at']
    list_filter = ['status', 'inquiry_type']
    search_fields = ['sender_name', 'sender_email', 'subject']
    readonly_fields = ['created_at', 'updated_at']
    fieldsets = (
        ('Sender', {'fields': ('sender_name', 'sender_email', 'sender_phone')}),
        ('Message', {'fields': ('inquiry_type', 'subject', 'message')}),
        ('RSVP', {'fields': ('attending', 'guest_count')}),
        ('Status', {'fields': ('status', 'admin_note')}),
        ('Target', {'fields': ('content_type', 'object_id')}),
        ('Timestamps', {'fields': ('created_at', 'updated_at'), 'classes': ('collapse',)}),
    )
