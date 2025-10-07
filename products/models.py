from django.db import models
#from sales.models import Sale, Delivery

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
    supplier = models.ForeignKey('Supplier', on_delete=models.CASCADE)
    product_name = models.CharField(max_length=100, choices=PRODUCT_NAME)
    product_type = models.CharField(max_length=20, choices=PRODUCT_TYPES)
    colors = models.CharField(max_length=30, choices=COLORS)
    quantity = models.PositiveIntegerField()
    cost_price = models.DecimalField(max_digits=10, decimal_places=2)
    selling_price = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return f"{self.product_name}"
 
class Customer(models.Model):
    date = models.DateField(auto_now_add=True)
    name = models.CharField(max_length=100)
    phone_number = models.CharField(max_length=25)
    email = models.EmailField(max_length=100, blank=True, null=True)
    address = models.CharField(max_length=50)

    def __str__(self):
        return f"{self.name}"
   

    
class Supplier(models.Model):
    date = models.DateField(auto_now_add=True)
    name = models.CharField(max_length=100)
    phone_number = models.CharField(max_length=25)
    email = models.EmailField(max_length=100, blank=True, null=True)
    address = models.CharField(max_length=50)
    
    def __str__(self):
        return f"{self.name}"
   


   

