from django.urls import path
from .views import available_slots


urlpatterns = [
path('', available_slots, name='available_slots'),
]