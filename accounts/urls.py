from django.urls import path
from django.contrib.auth.models import User
from .views import *


urlpatterns = [
    path('register/', register_user_api_view),
    path('login/' , login_api_view),
    path('logout/' ,logged_out_view),
]