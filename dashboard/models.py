from django.db import models

# Create your models here.
from django.utils import timezone

class AirQuality(models.Model):
    date = models.DateField(default=timezone.now)
    pm25 = models.FloatField()
    pm10 = models.FloatField()
    ozone = models.FloatField()
    no2 = models.FloatField()
    so2 = models.FloatField()

    def __str__(self):
        return f"Air Quality on {self.date}"
