from django.shortcuts import render
from django.db.models import Sum
from sales.models import Sale
from products.models import Product
from home.models import Staff
from sales.models import Delivery
from products.models import Supplier
from products.models import Customer

def dashboard_view(request):
    total_sales = Sale.objects.aggregate(total=Sum('selling_price'))['total'] or 0
    total_stock = Product.objects.aggregate(stock=Sum('quantity'))['stock'] or 0
    total_staff = Staff.objects.count()
    total_deliveries = Delivery.objects.count()
    total_suppliers = Supplier.objects.count()
    total_customers = Customer.objects.count()
    product_count = Product.objects.count()

    context = {
        'total_sales': total_sales,
        'total_stock': total_stock,
        'total_staff': total_staff,
        'total_deliveries': total_deliveries,
        'total_suppliers': total_suppliers,
        'total_customers': total_customers,
        'product_count': product_count,
    }
    return render(request, 'home.html', context)

