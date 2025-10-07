from django.urls import path
from . import views

urlpatterns = [
    path("", views.product_list, name="product_list"),
    path("create/", views.product_create, name="product_create"),
    path("products/<int:pk>/edit/", views.product_edit, name="product_edit"),
    path("products/delete/<int:pk>/", views.product_delete, name="product_delete"),
    path("customers/", views.customer_list, name="customer_list"),
    path("customer/create/", views.customer_create, name="customer_create"),
    path("customers/<int:pk>/edit/", views.customer_edit, name="customer_edit"),
    path("customers/delete/<int:pk>/", views.customer_delete, name="customer_delete"),
    path("suppliers/", views.supplier_list, name="supplier_list"),
    path("supplier/create/", views.supplier_create, name="supplier_create"),
    path("suppliers/<int:pk>/edit/", views.supplier_edit, name="supplier_edit"),
    path("suppliers/delete/<int:pk>/", views.supplier_delete, name="supplier_delete"),
]