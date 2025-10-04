from django.db import models

# Create your models here.
from django.shortcuts import render
from .models import Sale, Product

def dashboard_view(request):
    total_sales = Sale.objects.aggregate(total=models.Sum('amount'))['total'] or 0
    total_stock = Product.objects.aggregate(stock=models.Sum('quantity'))['stock'] or 0
    product_count = Product.objects.count()

    context = {
        'total_sales': total_sales,
        'total_stock': total_stock,
        'product_count': product_count,
    }
    return render(request, 'dashboard.html', context)
