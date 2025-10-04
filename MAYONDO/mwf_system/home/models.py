from django.db import models
# Users, AbstractUser (Username,email,password)
from django.contrib.auth.models import AbstractUser

# Create your models here.
class Staff(AbstractUser):
    #Add a role
    ROLES = [
        ('MANAGER', 'manager'),
        ('RECEPTIONIST', 'receptionist')
    ]
    role = models.CharField(max_length=20, choices=ROLES, default='RECEPTIONIST')

    def __str__(self):
        return str(self.username)

