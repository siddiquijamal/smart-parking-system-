from django.urls import path
from .views import reserve_slot


urlpatterns = [
path('reserve/<int:slot_id>/', reserve_slot, name='reserve'),
]