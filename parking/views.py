from django.shortcuts import render

# Create your views here.

from django.shortcuts import render
from .models import ParkingSlot


def available_slots(request):
    slots = ParkingSlot.objects.filter(status='AVAILABLE')
    return render(request, 'available_slots.html', {'slots': slots})