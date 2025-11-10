from django.urls import path
from .views import *

urlpatterns = [
    path('post' ,post_list_create),
    path('posts/<int:pk>' ,post_detail),
]