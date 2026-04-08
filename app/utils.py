# app/utils.py
from django.core.mail import send_mail
from django.conf import settings
from .models import EmailOTP

def send_otp_email(email):
    otp_entry = EmailOTP.create_otp(email)
    subject = "Your OTP Code"
    message = f"Your One-Time Password is: {otp_entry.otp}"
    
    send_mail(subject, message, settings.DEFAULT_FROM_EMAIL, [email])
    return otp_entry