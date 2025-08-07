from django.db import models

# Create your models here.
class flight_info(models.Model):
    flight_id = models.CharField(max_length=100)
    name = models.CharField(max_length=100)
    starting_from = models.CharField(max_length=100)
    destination = models.CharField(max_length=100)
    strat_time = models.TimeField()
    end_time = models.TimeField()
    ticke_price = models.IntegerField()
    no_of_passenger = models.IntegerField()
    flight_type = models.CharField(max_length=100)
