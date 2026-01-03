from django.db import models


class Destination(models.Model):
    name = models.CharField (max_length=50)
    img = models.ImageField( upload_to='pics', height_field=None, width_field=None, max_length=None)
    desc = models.TextField()
    price = models.IntegerField()
    offer = models.BooleanField(default=False)

# Create your models here.
