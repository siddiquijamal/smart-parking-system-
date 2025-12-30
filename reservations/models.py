from django.db import models

# Create your models here.
from django.db import models
from django.contrib.auth.models import User



from django.db import models
from django.contrib.auth.models import User
from parking.models import ParkingSlot


class Reservation(models.Model):

    STATUS_CHOICES = (
        ('reserved', 'Reserved'),
        ('occupied', 'Occupied'),
        ('completed', 'Completed'),
        ('cancelled', 'Cancelled'),
    )

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='reservations'
    )

    slot = models.ForeignKey(
        ParkingSlot,
        on_delete=models.CASCADE,
        related_name='reservations'
    )

    vehicle_number = models.CharField(
        max_length=20
    )

    start_time = models.DateTimeField()
    end_time = models.DateTimeField(null=True, blank=True)

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='reserved'
    )

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.vehicle_number} - {self.slot} ({self.status})"



