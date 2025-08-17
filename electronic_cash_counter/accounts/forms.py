from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import CustomUser, ChequeBookRequest

class CustomUserCreationForm(UserCreationForm):
    class Meta:
        model = CustomUser
        fields = ('username', 'email', 'user_type')

class ChequeBookRequestForm(forms.ModelForm):
    class Meta:
        model = ChequeBookRequest
        fields = ['account', 'number_of_leaves']
        widgets = {
            'number_of_leaves': forms.Select(choices=[(25, '25'), (50, '50'), (100, '100')])
        }

from .models import StopPaymentRequest

class StopPaymentRequestForm(forms.ModelForm):
    class Meta:
        model = StopPaymentRequest
        fields = ['account', 'cheque_number', 'reason']
        widgets = {
            'reason': forms.Textarea(attrs={'rows': 3}),
        }

from django import forms
from .models import CashierProfile

class AddCashierForm(forms.Form):
    cashier_id = forms.CharField(max_length=30, label="Cashier ID")
    name = forms.CharField(max_length=100, label="Cashier Name")
    mobile = forms.CharField(max_length=20, label="Mobile Number")
    address = forms.CharField(max_length=255, label="Address")
    email = forms.EmailField(label="Email ID")
    username = forms.CharField(max_length=150, label="Username")
    password = forms.CharField(widget=forms.PasswordInput, label="Password")
