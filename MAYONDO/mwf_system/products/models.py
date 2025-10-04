from django.db import models

# Create your models here.
class Product(models.Model):
    PRODUCT_TYPES = [
        ('wood', 'Wood'),
        ('home_furniture', 'Home Furniture'),
    ]
    PRODUCT_NAME = [
        ('beds', 'Beds'),
        ('sofa', 'Sofa'),
        ('dining_tables', 'Dining Tables'),
        ('cupboards', 'Cupboards'),
        ('drawers', 'Drawers'),
        ('chairs', 'Chairs'),
        ('desks', 'Desks'),
        ('carbinets', 'Cabinets'),
        ('poles', 'Poles'),
        ('timber', 'Timber'),
        ('soft_wood', 'Soft Wood'),
        ('hard_wood', 'Hard Wood'),
    ]
    COLORS = [
        ('oak', 'Oak'),
        ('walnut', 'Walnut'),
        ('teak', 'Teak'),
        ('cherry', 'Cherry'),  
        ('navy', 'Navy'),
        ('olive', 'Olive'),
        ('cream', 'Cream'),
        ('taupe', 'Taupe'),
        ('teal', 'Teal'),
    ]
    date_added = models.DateField(auto_now_add=True)
    #delivery_date = models.DateField(auto_now_add=True)
    #address = models.CharField(max_length=50)
    #customer = models.ForeignKey('Customer', on_delete=models.CASCADE)
    supplier = models.ForeignKey('Supplier', on_delete=models.CASCADE)
    #phone_number = models.DecimalField(max_digits=15, decimal_places=2)
    #email = models.EmailField(max_length=100, blank=True, null=True)
    product_name = models.CharField(max_length=100, choices=PRODUCT_NAME)
    product_type = models.CharField(max_length=10, choices=PRODUCT_TYPES)
    color = models.CharField(max_length=30, choices=COLORS)
    quantity = models.PositiveIntegerField()
    cost_price = models.DecimalField(max_digits=10, decimal_places=2)
    selling_price = models.DecimalField(max_digits=10, decimal_places=2)
    #delivery_required = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.customer}"
 
# class Delivery(models.Model):
#     PRODUCT_TYPES = [
#         ('wood', 'Wood'),
#         ('furniture', 'Furniture'),
#     ]
#     PRODUCT_NAME = [
#         ('beds', 'Beds'),
#         ('sofa', 'Sofa'),
#         ('dining_tables', 'Dining Tables'),
#         ('cupboards', 'Cupboards'),
#         ('drawers', 'Drawers'),
#         ('chairs', 'Chairs'),
#         ('desks', 'Desks'),
#         ('carbinets', 'Cabinets'),
#         ('timber', 'Timber'),
#         ('soft_wood', 'Soft Wood'),
#         ('hard_wood', 'Hard Wood'),
#     ]
#     COLORS = [
#         ('oak', 'Oak'),
#         ('walnut', 'Walnut'),
#         ('teak', 'Teak'),
#         ('cherry', 'Cherry'),  
#         ('navy', 'Navy'),
#         ('olive', 'Olive'),
#         ('cream', 'Cream'),
#         ('taupe', 'Taupe'),
#         ('teal', 'Teal'),
#     ]
    
#     address = models.CharField(max_length=50)
#     customer = models.ForeignKey('Customer', on_delete=models.CASCADE)
#     phone_number = models.DecimalField(max_digits=15, decimal_places=2)
#     email = models.EmailField(max_length=100, blank=True, null=True)
#     product_name = models.CharField(max_length=100, choices=PRODUCT_NAME)
#     type = models.CharField(max_length=30, choices=PRODUCT_TYPES)
#     quantity = models.PositiveIntegerField()
#     color = models.CharField(max_length=30, choices=COLORS) 

class Customer(models.Model):
    date = models.DateField(auto_now_add=True)
    name = models.CharField(max_length=100)
    phone_number = models.CharField(max_length=25)
    email = models.EmailField(max_length=100, blank=True, null=True)
    address = models.CharField(max_length=50)
    product_name = models.ForeignKey('Product', on_delete=models.CASCADE)  

class Supplier(models.Model):
    date = models.DateField(auto_now_add=True)
    name = models.CharField(max_length=100)
    phone_number = models.CharField(max_length=25)
    email = models.EmailField(max_length=100, blank=True, null=True)
    address = models.CharField(max_length=50)
    product_type = models.ForeignKey('Product', on_delete=models.CASCADE)


   

