from django.db import models
from django.conf import settings
from properties.models import Property

class Booking(models.Model):
    guest = models.ForeignKey(settings.AUTH_USER_MODEL,
                              on_delete=models.CASCADE,
                              related_name='bookings')

    property = models.ForeignKey(Property,
                                  on_delete=models.CASCADE,
                                  related_name='property_bookings')

    check_in = models.DateField()
    check_out = models.DateField()
    total_price = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return f"{self.guest.username} - {self.property.title}"