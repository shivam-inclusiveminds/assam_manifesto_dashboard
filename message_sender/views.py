from django.shortcuts import render
from django.http import JsonResponse

from .services import send_sms_message   # UPDATED → using SMS sending function


# Only for testing purpose
def test_sms(request):
    phone = request.GET.get("phone")
    name = request.GET.get("name", "User")
    lang = request.GET.get("lang", "as")   # Optional language parameter

    success = send_sms_message(phone, name, lang)

    return JsonResponse({"success": success})

