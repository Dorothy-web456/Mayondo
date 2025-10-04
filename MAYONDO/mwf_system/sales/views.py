from django.shortcuts import render, redirect
from .models import Sale, Delivery
from .forms import SaleForm, DeliveryForm

# Create your views here.
def sale_list(request):
    sales = Sale.objects.all()
    return render(request, "sales/order_list.html", {"sales": sales})

def sale_create(request):
    if request.method == 'POST':
        form = SaleForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('order_list')
    else:
        form = SaleForm()
    context = {"form": form}
    return render(request, "sales/order_form.html", context)

def delivery_list(request):
    deliveries = Delivery.objects.all()
    return render(request, "sales/delivery_list.html", {"deliveries": deliveries})

def delivery_create(request):
    if request.method == 'POST':
        form = DeliveryForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('delivery_list') 
    else:
        form = DeliveryForm()
    context = {"form": form}
    return render(request, "sales/delivery_form.html", context)

def sale_edit(request, sale_id):
    context = {"form": []}
    return render(request, "sales/order_form.html", context)

def delivery_edit(request, delivery_id):
    context = {"form": []}
    return render(request, "sales/sale_form.html", context)

def sale_delete(request, sale_id):
    pass

def delivery_delete(request, delivery_id):
    pass

