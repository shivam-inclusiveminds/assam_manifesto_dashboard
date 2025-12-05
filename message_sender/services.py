from twilio.rest import Client
from .models import MessageLog

from dotenv import load_dotenv
import os

load_dotenv()


def send_sms_message(to_number, user_name, lang="as"):
    # Your Twilio Credentials
    account_sid = os.getenv("TWILIO_ACCOUNT_SID") 
    auth_token = os.getenv("TWILIO_AUTH_TOKEN") 

    messaging_service_sid = os.getenv("TWILIO_MESSAGE_SID")  # REQUIRED

    client = Client(account_sid, auth_token)

    # Language Based Message
    if lang == "en":
        message_text = (
            f"Dear {user_name}, thank you for sharing your aspirations with Assam Congress. "
            "We value your trust, we hear your voice, and we are committed to turning these hopes into action "
            "as we build a Progressive Assam with a People’s Manifesto for 2026."
        )
    else:
        message_text = (
            f"শ্ৰদ্ধেয় {user_name}, আপোনাৰ আকাংক্ষাখিনি অসম কংগ্ৰেছৰ সৈতে প্ৰকাশ কৰাৰ বাবে ধন্যবাদ। "
            "আমি আপোনাৰ বিশ্বাসক মূল্য দিওঁ, আপোনাৰ মনৰ কথা শুনো লগতে, আমি আপোনাৰ ওচৰত প্ৰতিশ্ৰুতিবদ্ধ যে, "
            "যেতিয়া আমি ২০২৬ৰ জনতাৰ ইস্তাহাৰৰ দ্বাৰা এখন প্ৰগতিশীল অসমৰ নিৰ্মাণ কৰিম, "
            "আপোনাৰ এই আশা-আকাংক্ষাখিনি আমি বাস্তৱায়িত কৰিম।"
        )


    try:
        msg = client.messages.create(
            body=message_text,
            messaging_service_sid=messaging_service_sid,  # ✔ USE THIS
            to=f"+91{to_number}"
        )

        # Save Successful Log
        MessageLog.objects.create(
            name=user_name,
            phone=to_number,
            message_type="sms",
            message_text=message_text,
            message_sid=msg.sid,
            status=msg.status,
            lang=lang,
        )

        return True

    except Exception as e:

        # Save Failed Log
        MessageLog.objects.create(
            name=user_name,
            phone=to_number,
            message_type="sms",
            message_text=message_text,
            message_sid=None,
            status=f"failed: {str(e)}",
            lang=lang,
        )

        return False
