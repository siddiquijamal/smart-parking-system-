from django.shortcuts import render

# Create your views here.

from django.shortcuts import redirect
from django.contrib.auth.decorators import login_required
from parking.models import ParkingSlot
from .models import Reservation


@login_required
def reserve_slot(request, slot_id):
    slot = ParkingSlot.objects.get(id=slot_id)
    slot.status = 'RESERVED'
    slot.save()
    Reservation.objects.create(user=request.user, slot=slot)
    return redirect('available_slots')