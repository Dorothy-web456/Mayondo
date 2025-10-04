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
    product_name = models.CharField(max_length=100, choices=PRODUCT_NAME)
    type = models.CharField(max_length=10, choices=PRODUCT_TYPES)
    quantity = models.PositiveIntegerField()
    cost_price = models.DecimalField(max_digits=10, decimal_places=2)
    selling_price = models.DecimalField(max_digits=10, decimal_places=2)
    date_added = models.DateField(auto_now_add=True)

    def __str__(self):
        return f"{self.product_name} ({self.type})"
    
class Delivery(models.Model):
    PRODUCT_TYPES = [
        ('wood', 'Wood'),
        ('furniture', 'Furniture'),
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
    delivery_date = models.DateField(auto_now_add=True)
    address = models.CharField(max_length=50)
    customer = models.ForeignKey('Customer', on_delete=models.CASCADE)
    phone_number = models.DecimalField(max_digits=15, decimal_places=2)
    email = models.EmailField(max_length=100, blank=True, null=True)
    product_name = models.CharField(max_length=100, choices=PRODUCT_NAME)
    type = models.CharField(max_length=30, choices=PRODUCT_TYPES)
    quantity = models.PositiveIntegerField()
    color = models.CharField(max_length=30, choices=COLORS)
    delivery_required = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.customer}"

class Customer(models.Model):
    name = models.CharField(max_length=100)
    contact = models.CharField(max_length=100)

class Supplier(models.Model):
    name = models.CharField(max_length=100)
    contact = models.CharField(max_length=100)


   

