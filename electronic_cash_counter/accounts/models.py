from django.contrib.auth.models import AbstractUser
from django.db import models
from django.contrib.auth.models import User
from django.conf import settings

class CustomUser(AbstractUser):
    USER_TYPE_CHOICES = [
        ('CUSTOMER', 'Customer'),
        ('DEALER', 'Dealer'),
        ('PROVIDER', 'Provider'),
        ('ADMIN', 'Admin'),
    ]

    user_type = models.CharField(max_length=10, choices=USER_TYPE_CHOICES, default='CUSTOMER')

    def __str__(self):
        return f"{self.username} ({self.get_user_type_display()})"

class BankAccount(models.Model):
    # Add fields for the BankAccount model
    account_number = models.CharField(max_length=20, unique=True)
    user = models.ForeignKey(CustomUser, on_delete=models.CASCADE)
    balance = models.DecimalField(max_digits=12, decimal_places=2, default=0.00)

    def __str__(self):
        return f"{self.account_number} - {self.user.username}"

class ChequeBookRequest(models.Model):
    account = models.ForeignKey(BankAccount, on_delete=models.CASCADE)
    number_of_leaves = models.IntegerField(default=25)
    status_choices = [
        ('pending', 'Pending'),
        ('approved', 'Approved'),
        ('rejected', 'Rejected'),
        ('issued', 'Issued'),
    ]
    status = models.CharField(max_length=10, choices=status_choices, default='pending')
    request_date = models.DateTimeField(auto_now_add=True)
    issued_date = models.DateTimeField(null=True, blank=True)
    issued_by = models.ForeignKey(CustomUser, on_delete=models.SET_NULL, null=True, blank=True)

    def __str__(self):
        return f"{self.account.account_number} - {self.status}"

class StopPaymentRequest(models.Model):

    STATUS_CHOICES = (
        ('pending', 'Pending'),
        ('approved', 'Approved'),
        ('rejected', 'Rejected'),
    )

    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='pending')
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    account = models.ForeignKey(BankAccount, on_delete=models.CASCADE, null=True, blank=True)
    account_number = models.CharField(max_length=20)
    cheque_number = models.CharField(max_length=20)
    reason = models.TextField()
    date_requested = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Stop Payment Request by {self.user} for Cheque {self.cheque_number}"

class CashierProfile(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    cashier_id = models.CharField(max_length=30, unique=True)
    name = models.CharField(max_length=100)
    mobile = models.CharField(max_length=20)
    address = models.CharField(max_length=255)
    email = models.EmailField()

    def __str__(self):
        return f"{self.name} ({self.cashier_id})"

