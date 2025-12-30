from django.db import models

class ParkingSlot(models.Model):
    STATUS_CHOICES = (
        ('available', 'Available'),
        ('reserved', 'Reserved'),
        ('occupied', 'Occupied'),
    )

    slot_number = models.CharField(max_length=10, unique=True)
    status = models.CharField(
        max_length=10,
        choices=STATUS_CHOICES,
        default='available'
    )

    def __str__(self):
        return self.slot_number
