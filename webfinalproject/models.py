from django.db import models

class Favorites(models.Model):
    eventid = models.CharField(max_length=200)

class Notes(models.Model):
    eventid = models.CharField(max_length=200, unique=True)
    notes = models.TextField(blank=True, default='')

