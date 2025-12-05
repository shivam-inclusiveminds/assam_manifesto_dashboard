from django.db import models


class MessageLog(models.Model):
    MESSAGE_TYPES = (
        ("whatsapp", "WhatsApp"),
        ("sms", "SMS"),
    )

    name = models.CharField(max_length=100)
    phone = models.CharField(max_length=15)
    message_type = models.CharField(max_length=20, choices=MESSAGE_TYPES)
    message_text = models.TextField()
    message_sid = models.CharField(max_length=200, null=True, blank=True)
    
    # Increased size to avoid MySQL "Data too long" error
    status = models.TextField()   # Twilio error messages can be long

    lang = models.CharField(max_length=10, default="as")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.phone} - {self.message_type} - {self.status[:50]}"
