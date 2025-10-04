from django import forms
from sales.models import Sale, Delivery

class ProductForm(forms.ModelForm):
    class Meta:
        model = Sale
        fields = ["date","customer",  "product_type", "product_name", "quantity", "color", "payment_type", "delivery", cost_price", "selling_price"]
        error_messages ={
            'product_name':{'required': 'Please select the product name',},
            'product_type':{'required': 'Please select the product type'},
            'quantity':{'required': 'Please enter the quantity'},
            'color':{'required': 'Please select the color'},
            'cost_price':{'required': 'Please select the cost price'}
        }     
        widgets = {
            "check_in": forms.DateInput(attrs={"type": "date", "class": "form-control"}),
            "check_out": forms.DateInput(attrs={"type": "date", "class": "form-control"}),
        }
    def clean_cost_price(self):
        cost_price = self.cleaned_data['cost_price']
        if len(cost_price) <=5:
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
        fields = ["date", "name", "phone_number", "email", "address", "product_name"]
        error_messages ={
            'date':{'required': 'Please select the date',},
            'name':{'required': 'Please enter the customer name',},
            'phone_number':{'required': 'Please enter the phone number'},
            'address':{'required': 'Please enter the address'},
            'product_name':{'required': 'Please enter the product name'},  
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
        fields = ["date", "name", "phone_number", "email", "address", "product_type"]
        error_messages ={
            'date':{'required': 'Please select the date',},
            'name':{'required': 'Please enter the customer name',},
            'phone_number':{'required': 'Please enter the phone number'},
            'address':{'required': 'Please enter the address'},
            'product_type':{'required': 'Please enter the product type'},  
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
