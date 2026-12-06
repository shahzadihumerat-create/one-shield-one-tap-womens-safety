# account/utils.py
from twilio.rest import Client
from django.conf import settings
import random

def send_otp(phone):
    # Ensure phone has country code
    if not phone.startswith("+"):
        phone = "+91" + phone  # For India

    otp = random.randint(100000, 999999)
    client = Client(settings.TWILIO_ACCOUNT_SID, settings.TWILIO_AUTH_TOKEN)

    try:
        message = client.messages.create(
            to=phone,
            from_=settings.TWILIO_PHONE_NUMBER,
            body=f"Your OTP is {otp}"
        )
    except Exception as e:
        print("Twilio error:", e)
        return None

    return otp
