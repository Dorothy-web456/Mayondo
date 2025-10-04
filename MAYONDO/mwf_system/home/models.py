from django.db import models
# Users, AbstractUser (Username,email,password)
from django.contrib.auth.models import AbstractUser

# Create your models here.
class Staff(AbstractUser):
    ROLES = [
        ('MANAGER', 'manager'),
        ('SALES AGENT', 'sales_agent')
    ]
    role = models.CharField(max_length=20, choices=ROLES, default='SALES AGENT')

    def __str__(self):
        return str(self.username)

