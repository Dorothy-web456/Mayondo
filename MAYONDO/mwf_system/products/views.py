from django.shortcuts import render, redirect
from .models import Product, Customer, Supplier
from .forms import ProductForm, CustomerForm, SupplierForm

# Create your views here.
def product_list(request):
    products = Product.objects.all()
    return render(request, "products/product_list.html", {"products": products})

def product_create(request):
    if request.method == 'POST':
        form = ProductForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('product_list')
    else:
        form = ProductForm()
    context = {"form": form}
    return render(request, "products/product_form.html", context)

def customer_list(request):
    customers = Customer.objects.all()
    return render(request, "products/customer_list.html", {"customers": customers})

def customer_create(request):
    if request.method == 'POST':
        form = CustomerForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('customer_list') 
    else:
        form = CustomerForm()
    context = {"form": form}
    return render(request, "products/customer_form.html", context)

def supplier_list(request):
    supplier = Supplier.objects.all()
    return render(request, "products/supplier_list.html", {"supplier": supplier})

def supplier_create(request):
    if request.method == 'POST':
        form = SupplierForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('supplier_list') 
    else:
        form = CustomerForm()
    context = {"form": form}
    return render(request, "products/customer_form.html", context)


def product_edit(request, product_id):
    context = {"form": []}
    return render(request, "products/product_form.html", context)

def customer_edit(request, customer_id):
    context = {"form": []}
    return render(request, "products/customer_form.html", context)

def supplier_edit(request, supplier_id):
    context = {"form": []}
    return render(request, "guests/supplier_form.html", context)

def product_delete(request, product_id):
    pass

def customer_delete(request, customer_id):
    pass

def supplier_delete(request, supplier_id):
    pass
