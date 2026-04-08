from django.db import models

# Create your models here.
# app/models.py
import secrets
import string
from django.db import models
from django.utils import timezone
from datetime import timedelta

def generate_secure_otp(length=6):
    digits = string.digits
    return ''.join(secrets.choice(digits) for _ in range(length))

class EmailOTP(models.Model):
    email = models.EmailField()
    otp = models.CharField(max_length=6)
    created_at = models.DateTimeField(auto_now_add=True)
    expires_at = models.DateTimeField()

    def is_expired(self):
        return timezone.now() > self.expires_at

    @classmethod
    def create_otp(cls, email, expiry_minutes=5):
        otp = generate_secure_otp()
        expires_at = timezone.now() + timedelta(minutes=expiry_minutes)
        return cls.objects.create(email=email, otp=otp, expires_at=expires_at)