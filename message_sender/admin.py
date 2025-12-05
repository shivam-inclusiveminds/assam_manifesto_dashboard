from django.contrib import admin
from .models import MessageLog


@admin.register(MessageLog)
class MessageLogAdmin(admin.ModelAdmin):
    list_display = (
        "name",
        "phone",
        "message_type",
        "short_status",
        "created_at",
    )
    search_fields = (
        "name",
        "phone",
        "message_sid",
        "message_text",
        "status",
    )
    list_filter = ("message_type", "lang")

    readonly_fields = (
        "name",
        "phone",
        "message_type",
        "message_text",
        "message_sid",
        "status",
        "lang",
        "created_at",
    )

    def short_status(self, obj):
        """Show a clean short preview of the status in admin list view."""
        return (obj.status[:40] + "...") if len(obj.status) > 40 else obj.status

    short_status.short_description = "Status"
