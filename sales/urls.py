from django.urls import path
from . import views

urlpatterns = [
    path("", views.sale_list, name="sale_list"),
    path("create/", views.sale_create, name="sale_create"),
    path("<int:pk>/edit/", views.sale_edit, name="sale_edit"),
    path("delivery/", views.delivery_list, name="delivery_list"),
    path("delivery/create/", views.delivery_create, name="delivery_create"),
    path("delivery/<int:pk>/edit/", views.delivery_edit, name="delivery_edit"),
    path("reports/sales/", views.sales_report, name="sales_report"),

]

