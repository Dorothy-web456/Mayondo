from django import forms
from .models import Product, Customer, Supplier
from sales.models import Sale, Delivery


class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = ["supplier", "product_name", "product_type", "quantity", "colors","cost_price", "selling_price"]
        error_messages ={
            'supplier':{'required': 'Please select the supplier',},
            'product_name':{'required': 'Please select the product name',},
            'product_type':{'required': 'Please select the product type'},
            'quantity':{'required': 'Please enter the quantity'},
            'colors':{'required': 'Please select the color'},
            'cost_price':{'required': 'Please select the cost price'}
        }     
        widgets = {
            "check_in": forms.DateInput(attrs={"type": "date", "class": "form-control"}),
            "check_out": forms.DateInput(attrs={"type": "date", "class": "form-control"}),
        }
    def clean_cost_price(self):
        cost_price = self.cleaned_data['cost_price']
        if (cost_price) <=0:
            raise forms.ValidationError('please enter the correct amount')
        return cost_price
    
    def clean_phone_number(self):
        phone_number = self.cleaned_data['phone_number']
        if not phone_number:
            raise forms.ValidationError('please enter the phone number')
        if len(phone_number) <10:
            raise forms.ValidationError('Please enter the correct phone number')
        return phone_number

class CustomerForm(forms.ModelForm):
    class Meta:
        model = Customer
        fields = ["name", "phone_number", "email", "address"]
        error_messages ={
            'name':{'required': 'Please enter the customer name',},
            'phone_number':{'required': 'Please enter the phone number'},
            'email':{'required': 'Please enter your email'},
            'address':{'required': 'Please enter the address'}, 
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
    

class SupplierForm(forms.ModelForm):
    class Meta:
        model = Supplier
        fields = ["name", "phone_number", "email", "address"]
        error_messages ={
            'name':{'required': 'Please enter the customer name',},
            'phone_number':{'required': 'Please enter the phone number'},
            'email':{'required': 'Please enter your email'},
            'address':{'required': 'Please enter the address'},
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
