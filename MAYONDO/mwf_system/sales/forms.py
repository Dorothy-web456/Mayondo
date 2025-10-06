from django import forms
from .models import Sale, Delivery
from products.models import Customer, Product, Supplier

class SaleForm(forms.ModelForm):
    class Meta:
        model = Sale
        fields = ["customer", "product", "quantity", "payment_type", "delivery_status", "delivery_fee", "selling_price", "total_price", "sales_agent"]
        error_messages ={
            'customer':{'required': 'Please enter the customer'},
            'product':{'required': 'Please select the product type'},
            'quantity':{'required': 'Please enter the quantity'},
            'payment_type':{'required': 'Please select the payment type'},
            'delivery_status':{'required': 'Please select the delivery option'},
            'selling_price':{'required': 'Please enter the selling price'},
            'sales_agent':{'required': 'Please enter the name of the sales agent'}
        }     
        widgets = {
            "check_in": forms.DateInput(attrs={"type": "date", "class": "form-control"}),
            "check_out": forms.DateInput(attrs={"type": "date", "class": "form-control"}),
        }
    def clean_selling_price(self):
        selling_price = self.cleaned_data['selling_price']
        if len(selling_price) <=5:
            raise forms.ValidationError('please enter the correct amount')
        return selling_price
    
class DeliveryForm(forms.ModelForm):
    class Meta:
        model = Delivery
        fields = ["address",  "sales_id"]
        error_messages ={
            'address':{'required': 'Please enter the address'},
            'sales_id':{'required': 'Please enter the quantity'},  
        }
        widgets = {
            "check_in": forms.DateInput(attrs={"type": "date", "class": "form-control"}),
            "check_out": forms.DateInput(attrs={"type": "date", "class": "form-control"}),
        }

   

