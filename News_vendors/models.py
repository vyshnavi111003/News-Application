from django.db import models
from datetime import datetime
# Create your models here.
class News_vendors(models.Model):
    Vendor_name = models.CharField(max_length=200)
    description = models.TextField()
    email = models.EmailField()
    organisation = models.CharField(max_length=200)
    is_verified = models.BooleanField(blank=True)

    def __str__(self):
        return self.organisation
    