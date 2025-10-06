from django.shortcuts import render
from sales.models import Sale
from products.models import Product
from home.models import Staff
from sales.models import Delivery
from products.models import Supplier
from products.models import Customer

def dashboard_view(request):
    total_sales = Sale.objects.aggregate(total=models.Sum('amount'))['total'] or 0
    total_stock = Product.objects.aggregate(stock=models.Sum('quantity'))['stock'] or 0
    #product_count = Product.objects.

    context = {
        'total_sales': total_sales,
        'total_stock': total_stock,
        #'product_count': product_count,
    }
    return render(request, 'dashboard.html', context)

# def dashboard_home(request):
#     context = {
#         'total_sales': Sale.objects.count(),
#         'total_stock': Product.objects.count(),
#         'total_staff': Staff.objects.count(),
#         'total_deliveries': Delivery.objects.count(),
#         'total_suppliers': Supplier.objects.count(),
#         'total_customers': Customer.objects.count(),
#     }
#     return render(request, 'home/dashboard.html', context)