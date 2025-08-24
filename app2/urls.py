from django.urls import path
from .views import quotes

urlpatterns = [
    path('', quotes, name='quotes'),
]
