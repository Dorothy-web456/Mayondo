from django.shortcuts import render, redirect
from .models import Sale, Delivery
from .forms import SaleForm, DeliveryForm
from django.db.models import Sum, Count
from django.utils import timezone


# Create your views here.
def sale_list(request):
    sales = Sale.objects.all()
    return render(request, "order_list.html", {"sales": sales})

def sale_create(request):
    if request.method == 'POST':
        form = SaleForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('order_list')
    else:
        form = SaleForm()
    context = {"form": form}
    return render(request, "order_form.html", context)

def sales_report(request):
    today = timezone.now().date()
    month_start = today.replace(day=1)

    total_sales = Sale.objects.count()
    total_revenue = Sale.objects.aggregate(Sum('total_price'))['total_price__sum']
    monthly_revenue = Sale.objects.filter(date__gte=month_start).aggregate(Sum('total_price'))['total_price__sum']
    top_products = Sale.objects.values('product_name__name').annotate(total_sold=Sum('quantity')).order_by('-total_sold')[:5]

    context = {
        'total_sales': total_sales,
        'total_revenue': total_revenue,
        'monthly_revenue': monthly_revenue,
        'top_products': top_products,
    }
    return render(request, 'sales_report.html', context)


def delivery_list(request):
    deliveries = Delivery.objects.all()
    return render(request, "delivery_list.html", {"deliveries": deliveries})

def delivery_create(request):
    if request.method == 'POST':
        form = DeliveryForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('delivery_list') 
    else:
        form = DeliveryForm()
    context = {"form": form}
    return render(request, "delivery_form.html", context)

def sale_edit(request, sale_id):
    context = {"form": []}
    return render(request, "order_form.html", context)

def delivery_edit(request, delivery_id):
    context = {"form": []}
    return render(request, "sale_form.html", context)

def sale_delete(request, sale_id):
    pass

def delivery_delete(request, delivery_id):
    pass

