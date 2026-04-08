from django.urls import path
from . import views

urlpatterns = [
    path('',views.home,name='home'),
     path('send-otp/', views.send_otp_view, name='send_otp'),
      path('verify-otp/', views.verify_otp_view, name='verify_otp'),

]