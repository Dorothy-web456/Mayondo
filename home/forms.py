from django import forms
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from .models import Staff

class StaffForm(UserCreationForm):
    class Meta:
        model = Staff
        fields = ['username', 'email', 'password1', 'password2', 'role']
    username = forms.CharField(error_messages= {'required': 'Please enter the username'})  
    email = forms.EmailField(error_messages={'required': 'Please enter your email'})        
    password1 = forms.CharField(error_messages= {'required': 'Please enter the password'}) 
    password2 = forms.CharField(error_messages= {'required': 'Please confirm your password'})            
    #role = forms.CharField(error_messages= {'required': 'Please enter the role'}) 
class StaffAuthenticationForm(AuthenticationForm):
    error_messages = {
        'invalid_login': 'Please check your credentials and try again'
    }    
    username = forms.CharField(error_messages= {'required': 'Please enter the username'})             
    password = forms.CharField(error_messages= {'required': 'Please enter the password'}) 
    

# class TeamForm(forms.ModelForm):
#     class Meta:
#         model = Team
#         fields = ["first_name", "second_name", "position", "gross_pay", "phone_number", "alt_phone_number","nin_number", "email","address",]
#         error_messages ={
#             'first_name':{'required': 'Please enter the name',},
#             'second_name':{'required': 'Please enter the second name'},
#             'position':{'required': 'Please select the position'},
#             'gross_pay':{'required': 'Please enter the gross'},
#             'phone_number':{'required': 'Please input the phone number'},
#             'alt_phone_number':{'required': 'Please input the alternative number'},
#             'nin_number':{'required': 'Please enter your NIN number'},
#             'email':{'required': 'Please enter the email address'},
#             'address':{'required': 'Please enter the address'},
#             # 'date_joined':{'required': 'Please select the date joined, refer to the contract'},
#             # 'contract_expiry':{'required': 'Please select the contract expiry date'},
#         }     
#         widgets = {
#             "check_in": forms.DateInput(attrs={"type": "date", "class": "form-control"}),
#             "check_out": forms.DateInput(attrs={"type": "date", "class": "form-control"}),
#         }

    # def clean_email(self):
    #     email = self.cleaned_data.get('email')
    #     if email and not email.endswith('@example.com'):
    #         raise forms.ValidationError("Only example.com emails are allowed.")
    #     return email
    
    # def clean_phone_number(self):
    #     phone_number = self.cleaned_data['phone_number']
    #     if not phone_number:
    #         raise forms.ValidationError('please enter the phone number')
    #     if len(phone_number) <10:
    #         raise forms.ValidationError('Please enter the correct phone number')
    #     return phone_number
