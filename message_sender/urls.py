from django.urls import path
from . import views

app_name = "message_sender"

urlpatterns = [
    path("test-sms/", views.test_sms, name="test_sms"),
]
