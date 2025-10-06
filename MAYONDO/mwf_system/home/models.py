from django.db import models
# Users, AbstractUser (Username,email,password)
from django.contrib.auth.models import AbstractUser

# Create your models here.
class Staff(AbstractUser):
    ROLES = [
        ('MANAGER', 'manager'),
        ('SALES AGENT', 'sales_agent'),
        ('DELIVERY AGENT', 'delivery_agent'),
        ('LOADER', 'loader'),
    ]
    role = models.CharField(max_length=20, choices=ROLES, default='SALES AGENT')

    def __str__(self):
        return str(self.username)

# class Team(models.Model):
#     POSITIONS = [
#         ('MANAGER', 'manager'),
#         ('SALES AGENT', 'sales_agent'),
#         
#     ]
#     first_name = models.CharField(max_length=50)
#     second_name = models.CharField(max_length=50)
#     position = models.CharField(max_length=20, choices=POSITIONS, default='SALES AGENT')
#     gross_pay = models.DecimalField(max_digits=15, decimal_places=2)
#     phone_number = models.CharField(max_length=15)
#     alt_phone_number = models.CharField(max_length=15)
#     nin_number = models.CharField(max_length=20, unique=True)
#     email = models.EmailField()
#     address = models.CharField(max_length=50)
#     date_joined = models.DateField(auto_now_add=True)
#     contract_expiry = models.DateField(auto_now_add=True)

#     def __str__(self):
#         return str(self.first_name)

    