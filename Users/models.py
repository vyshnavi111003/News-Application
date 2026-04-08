from django.db import models
from datetime import datetime
# Create your models here.
class Users(models.Model):
    user_name = models.CharField(max_length=50)
    email = models.EmailField()
    phone = models.CharField(max_length=15)
    joined_date = models.DateTimeField(default=datetime.now, blank=True)

    def __str__(self):
        return self.user_name 