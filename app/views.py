#from django.shortcuts import render
#from django.core.mail import send_mail

# Create your views here.

#def home(request):
    #send_mail('hey sending from codewithkoti tutorial',
              #'Hi,this mail is coming from a tutorial',
              #'jamaplakoteswararao@gmail.com',
              #['chinthamani387@gmail.com'],
              #fail_silently=False)
    #return render(request,'home.html')
# app/views.py

from django.http import JsonResponse
from django.shortcuts import render
from .utils import send_otp_email
from .models import EmailOTP

def home(request):
    return render(request, 'home.html')
def send_otp_view(request):
    if request.method == "POST":
        email = request.POST.get("email")
        otp_entry = send_otp_email(email)   # returns EmailOTP instance
        return JsonResponse({
            "status": "success",
            "otp": otp_entry.otp,          # use the field, not the object
            "email": otp_entry.email,
            "expires_at": otp_entry.expires_at.isoformat()
        })
    else:
        return JsonResponse({"error": "Invalid request method"}, status=400)
def verify_otp_view(request):
    email = request.POST.get('email')
    entered_otp = request.POST.get('otp')
    try:
        otp_entry = EmailOTP.objects.filter(email=email, otp=entered_otp).latest('created_at')
    except EmailOTP.DoesNotExist:
        return JsonResponse({"status": "failed", "message": "Invalid OTP."})

    if otp_entry.is_expired():
        return JsonResponse({"status": "expired", "message": "OTP has expired."})

    otp_entry.delete()  # prevent reuse
    return JsonResponse({"status": "success", "message": "OTP verified successfully."})