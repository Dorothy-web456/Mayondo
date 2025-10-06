from django.urls import path
from . import views

urlpatterns = [
    path('dashboad/', views.dashboard_view, name='dashboard_view'),  # Main dashboard view
#     path('sales/total/', views.total_sales, name='total_sales'),
#     path('stock/total/', views.total_stock, name='total_stock'),
#     path('staff/total/', views.total_staff, name='total_staff'),
#     path('deliveries/total/', views.total_deliveries, name='total_deliveries'),
#     path('suppliers/total/', views.total_suppliers, name='total_suppliers'),
#     path('customers/total/', views.total_customers, name='total_customers'),
#     path('dashboard/', include('dashboard.urls')),

]