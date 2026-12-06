# from django.db import models
# from django.contrib.auth.models import User
#
# class EmergencyContact(models.Model):
#     user = models.ForeignKey(User, on_delete=models.CASCADE)
#     name = models.CharField(max_length=100)
#     phone = models.CharField(max_length=15)
#
#     def __str__(self):
#         return f"{self.name} - {self.phone}"
# from django.db import models
#
# # Create your models here.
from django.db import models
from django.contrib.auth.models import User


class EmergencyContact(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    phone = models.CharField(max_length=15)

    # Safe zone fields
    location_name = models.CharField(max_length=100, blank=True, null=True)
    lat = models.FloatField(blank=True, null=True)   # must be FloatField
    lng = models.FloatField(blank=True, null=True)   # must be FloatField

    def __str__(self):
        return f"{self.name} - {self.phone}"
