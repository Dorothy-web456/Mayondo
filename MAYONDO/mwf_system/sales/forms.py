from django import forms
from sales.models import Sale, Delivery

class SaleForm(forms.ModelForm):
    class Meta:
        model = Sale
        fields = ["date","customer",  "product_type", "product_name", "quantity", "color", "payment_type", "delivery", "delivery_fee", "selling_price", "total_price", "sales_agent"]
        error_messages ={
            'date':{'required': 'Please enter the date'},
            'customer':{'required': 'Please enter the customer'},
            'product_type':{'required': 'Please select the product type'},
            'product_name':{'required': 'Please select the product name'},
            'quantity':{'required': 'Please enter the quantity'},
            'color':{'required': 'Please select the color'},
            'payment_type':{'required': 'Please select the payment type'},
            'delivery':{'required': 'Please select the delivery option'},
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
        fields = ["date", "address", "customer", "phone_number", "email", "product_type", "product_name", "color", "quantity"]
        error_messages ={
            'date':{'required': 'Please select the date',},
            'address':{'required': 'Please enter the address'},
            'customer':{'required': 'Please enter the customer'},
            'phone_number':{'required': 'Please enter the phone number'},
            'product_type':{'required': 'Please select the product type',},
            'product_name':{'required': 'Please enter the product name'},  
            'quantity':{'required': 'Please enter the quantity'},  
        }
        widgets = {
            "check_in": forms.DateInput(attrs={"type": "date", "class": "form-control"}),
            "check_out": forms.DateInput(attrs={"type": "date", "class": "form-control"}),
        }

    def clean_phone_number(self):
        phone_number = self.cleaned_data['phone_number']
        if not phone_number:
            raise forms.ValidationError('please enter the phone number')
        if len(phone_number) <10:
            raise forms.ValidationError('Please enter the correct phone number')
        return phone_number
    

