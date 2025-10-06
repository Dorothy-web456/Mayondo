from django.shortcuts import render, redirect, get_object_or_404
from .models import Product, Customer, Supplier
from .forms import ProductForm, CustomerForm, SupplierForm

# Create your views here.
def product_list(request):
    all_products = Product.objects.all()
    context = {
        "all_products": all_products
    }
    return render(request, "product_list.html", context)

def product_create(request):
    if request.method == 'POST':
        form = ProductForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('product_list')
    else:
        form = ProductForm()
    context = {"form": form}
    return render(request, "product_form.html", context)

def customer_list(request):
    customers = Customer.objects.all()
    return render(request, "customer_list.html", {"customers": customers})

def customer_create(request):
    if request.method == 'POST':
        form = CustomerForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('customer_list') 
    else:
        form = CustomerForm()
    context = {"form": form}
    return render(request, "customer_form.html", context)

def supplier_list(request):
    suppliers = Supplier.objects.all()
    return render(request, "supplier_list.html", {"suppliers": suppliers})

def supplier_create(request):
    if request.method == 'POST':
        form = SupplierForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('supplier_list') 
    else:
        form = CustomerForm()
    context = {"form": form}
    return render(request, "supplier_form.html", context)

def product_edit(request, product_id):
    product = get_object_or_404(Product, pk=product_id)
    form = ProductForm(instance=product)
    context = {"form": form}
    return render(request, "product_form.html", context)

# def product_edit(request, product_id):
#     context = {"form": []}
#     return render(request, "products/product_form.html", context)

def customer_edit(request, customer_id):
    context = {"form": []}
    return render(request, "customer_form.html", context)

def supplier_edit(request, supplier_id):
    context = {"form": []}
    return render(request, "supplier_form.html", context)

def product_delete(request, product_id):
    pass

def customer_delete(request, customer_id):
    pass

def supplier_delete(request, supplier_id):
    pass
