from django.db import models

# Create your models here.
class Sale(models.Model):
    PAYMENT_TYPES = [
        ('cash', 'Cash'),
        ('cheque', 'Cheque'),
        ('overdraft', 'Bank Overdraft'),
    ]
    date = models.DateField(auto_now_add=True)
    customer = models.ForeignKey('products.Customer', on_delete=models.CASCADE)
    product = models.ForeignKey('products.Product', on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField()
    payment_type = models.CharField(max_length=10, choices=PAYMENT_TYPES)
    sales_agent = models.ForeignKey('accounts.Staff', on_delete=models.SET_NULL, null=True)
    delivery = models.BooleanField(default=False)
