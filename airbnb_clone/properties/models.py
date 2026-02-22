from django.db import models
from django.conf import settings

class Property(models.Model):
    owner = models.ForeignKey(settings.AUTH_USER_MODEL,
                              on_delete=models.CASCADE,
                              related_name='properties')

    title = models.CharField(max_length=200)
    city = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    description = models.TextField()
    image = models.ImageField(upload_to='property_images/')
    # Optional coordinates for map features
    latitude = models.DecimalField(max_digits=9, decimal_places=6, null=True, blank=True)
    longitude = models.DecimalField(max_digits=9, decimal_places=6, null=True, blank=True)
    
    # Amenities
    no_of_rooms = models.IntegerField(default=1, help_text="Number of rooms")
    ac = models.BooleanField(default=False, verbose_name="Air Conditioning")
    freezer = models.BooleanField(default=False)
    oven = models.BooleanField(default=False)
    washing_machine = models.BooleanField(default=False)
    geyser = models.BooleanField(default=False, verbose_name="Water Heater (Geyser)")
    amenities = models.TextField(blank=True, help_text="Other amenities (comma-separated)")

    def __str__(self):
        return self.title
    
    def get_amenities_list(self):
        """Return list of available amenities"""
        amenities = []
        if self.no_of_rooms:
            amenities.append(f"Rooms: {self.no_of_rooms}")
        if self.ac:
            amenities.append("AC")
        if self.freezer:
            amenities.append("Freezer")
        if self.oven:
            amenities.append("Oven")
        if self.washing_machine:
            amenities.append("Washing Machine")
        if self.geyser:
            amenities.append("Water Heater")
        if self.amenities:
            amenities.extend(self.amenities.split(','))
        return amenities