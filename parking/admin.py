from django.contrib import admin

# Register your models here.

from django.contrib import admin
from .models import ParkingArea, ParkingSlot


admin.site.register(ParkingArea)
admin.site.register(ParkingSlot)