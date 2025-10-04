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
    product_type = models.ForeignKey('products.Product', on_delete=models.CASCADE)
    product_name = models.ForeignKey('products.Product', on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField()
    colors = models.ForeignKey('products.Product', on_delete=models.CASCADE)
    payment_type = models.CharField(max_length=10, choices=PAYMENT_TYPES)
    delivery = models.BooleanField(default=False)
    delivery_fee = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)
    selling_price = models.DecimalField(max_digits=10, decimal_places=2)
    total_price = models.DecimalField(max_digits=10, decimal_places=2)
    sales_agent = models.ForeignKey('accounts.Staff', on_delete=models.SET_NULL, null=True)

    def total(self):
        total_price = self.selling_price * self.quantity
        if self.delivery:
            return total_price + (total_price * 0.05) 
        return total_price
    
    # return f"{self.quantity} {self.product.name} for {self.customer.name}"

class Delivery(models.Model):
    date = models.DateField(auto_now_add=True)
    address = models.CharField(max_length=50)
    customer = models.ForeignKey('products.Customer', on_delete=models.CASCADE)
    phone_number = models.DecimalField(max_digits=15, decimal_places=2)
    email = models.EmailField(max_length=100, blank=True, null=True)
    product_type = models.ForeignKey('products.Product', on_delete=models.CASCADE)
    product_name = models.ForeignKey('products.Product', on_delete=models.CASCADE)
    color = models.ForeignKey('products.Product', on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField()
   