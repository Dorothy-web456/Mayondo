from django.db import models
#from products.models import Customerclear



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
    payment_type = models.CharField(max_length=20, choices=PAYMENT_TYPES)
    delivery_status = models.BooleanField(default=False)
    delivery_fee = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)
    selling_price = models.DecimalField(max_digits=10, decimal_places=2)
    total_price = models.DecimalField(max_digits=10, decimal_places=2)
    sales_agent = models.ForeignKey('home.Staff', on_delete=models.SET_NULL, null=True)
  

    def total_sales(self):
        total_price = self.selling_price * self.quantity
        if self.delivery_status:
            return total_price + (total_price * 0.05) 
        return total_price
    
    #return f"{self.quantity} {self.product.name} for {self.customer.name}"

class Delivery(models.Model):
    address = models.CharField(max_length=50)
    sales_id = models.ForeignKey('Sale', on_delete=models.CASCADE)
    
    