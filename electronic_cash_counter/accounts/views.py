from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from .models import CustomUser, CashierProfile
from .forms import CustomUserCreationForm, AddCashierForm
from django.contrib import messages
from django.utils import timezone
from .models import ChequeBookRequest, StopPaymentRequest
from .forms import ChequeBookRequestForm
from .forms import StopPaymentRequestForm
from django.contrib.auth.decorators import login_required
from django.http import HttpResponse
from django.contrib.auth.decorators import login_required, user_passes_test

def register_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password1']
        password2 = request.POST['password2']

        if password != password2:
            messages.error(request, "Passwords do not match")
            return redirect('register')

        if CustomUser.objects.filter(username=username).exists():
            messages.error(request, "Username already exists")
            return redirect('register')

        user = CustomUser.objects.create_user(username=username, password=password)
        user.save()

        messages.success(request, "Account created successfully! Please log in.")
        return redirect('login')

    return render(request, 'account/register.html')

def user_login(request):
    if request.method == "POST":
        username = request.POST.get('username')  # UserID field
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            if user.is_superuser:  # Admin
                return redirect('admin_dashboard')
            else:  # Customer
                return redirect('select_restaurant')  
        else:
            messages.error(request, "Invalid UserID or Password")
            return redirect('login')

    return render(request, 'account/login.html')


def logout_view(request):
    logout(request)
    return redirect('login')

@login_required
def customer_dashboard(request):
    return HttpResponse("Customer Dashboard")

@login_required
def dealer_dashboard(request):
    return HttpResponse("Dealer Dashboard")

@login_required
def provider_dashboard(request):
    return HttpResponse("Provider Dashboard")

@login_required
def admin_dashboard(request):
    return HttpResponse("Admin Dashboard")


@login_required
def request_cheque_book(request):
    if request.method == 'POST':
        form = ChequeBookRequestForm(request.POST)
        if form.is_valid():
            cheque_request = form.save(commit=False)
            cheque_request.status = 'pending'
            cheque_request.save()
            messages.success(request, 'Cheque book request submitted successfully!')
            return redirect('cheque-book-requests')
    else:
        form = ChequeBookRequestForm()
    return render(request, 'bank/request_cheque_book.html', {'form': form})

@login_required
def view_cheque_requests(request):
    if request.user.is_superuser:
        requests = ChequeBookRequest.objects.all()
    else:
        requests = ChequeBookRequest.objects.filter(account__user=request.user)
    return render(request, 'bank/view_cheque_requests.html', {'requests': requests})

@login_required
def approve_cheque_request(request, pk):
    cheque = get_object_or_404(ChequeBookRequest, pk=pk)
    cheque.status = 'approved'
    cheque.issued_by = request.user
    cheque.issued_date = timezone.now()
    cheque.save()
    messages.success(request, 'Cheque book approved and marked as issued.')
    return redirect('cheque-book-requests')

@login_required
def request_stop_payment(request):
    if request.method == 'POST':
        form = StopPaymentRequestForm(request.POST)
        if form.is_valid():
            stop_request = form.save(commit=False)
            stop_request.user = request.user
            stop_request.save()
            messages.success(request, 'Stop payment request submitted successfully.')
            return redirect('dashboard')
    else:
        form = StopPaymentRequestForm()

    return render(request, 'account/request_stop_payment.html', {'form': form})

def admin_stop_payment_list(request):
    requests = StopPaymentRequest.objects.all().order_by('-request_date')
    return render(request, 'admin_stop_payments/list.html', {'requests': requests})

# Approve a stop payment request
def approve_stop_payment(request, request_id):
    stop_request = get_object_or_404(StopPaymentRequest, id=request_id)
    stop_request.status = 'Approved'
    stop_request.save()
    messages.success(request, "Stop payment request approved.")
    return redirect('admin_stop_payment_list')

# Reject a stop payment request
def reject_stop_payment(request, request_id):
    stop_request = get_object_or_404(StopPaymentRequest, id=request_id)
    stop_request.status = 'Rejected'
    stop_request.save()
    messages.warning(request, "Stop payment request rejected.")
    return redirect('admin_stop_payment_list')

def is_admin(user):
    return user.is_authenticated and user.is_superuser

@login_required
@user_passes_test(is_admin)
def admin_dashboard(request):
    return render(request, 'admin_dashboard.html')

@login_required
@user_passes_test(is_admin)
def add_cashier(request):
    if request.method == 'POST':
        form = AddCashierForm(request.POST)
        if form.is_valid():
            data = form.cleaned_data
            if not CustomUser.objects.filter(username=data['username']).exists() and not CashierProfile.objects.filter(cashier_id=data['cashier_id']).exists():
                user = CustomUser.objects.create_user(
                    username=data['username'],
                    password=data['password'],
                    email=data['email'],
                    first_name=data['name']
                )
                CashierProfile.objects.create(
                    user=user,
                    cashier_id=data['cashier_id'],
                    name=data['name'],
                    mobile=data['mobile'],
                    address=data['address'],
                    email=data['email']
                )
                messages.success(request, 'Cashier added successfully!')
                return redirect('add_cashier')
            else:
                messages.error(request, 'Username or Cashier ID already exists!')
    else:
        form = AddCashierForm()
    return render(request, 'add_cashier.html', {'form': form})

@login_required
@user_passes_test(is_admin)
def cashier_login_details(request):
    # Dummy data for now; replace with real login tracking if available
    logins = [
        {'cashier': 'cashier1', 'time': '2025-08-15 09:00', 'ip': '192.168.1.10'},
        {'cashier': 'cashier2', 'time': '2025-08-15 10:30', 'ip': '192.168.1.11'},
    ]
    return render(request, 'cashier_login_details.html', {'logins': logins})

@login_required
@user_passes_test(is_admin)
def transaction_details(request):
    # Dummy data for now; replace with real transaction data if available
    transactions = [
        {'id': 1, 'cashier': 'cashier1', 'amount': 1000, 'date': '2025-08-15', 'type': 'Deposit'},
        {'id': 2, 'cashier': 'cashier2', 'amount': 500, 'date': '2025-08-15', 'type': 'Withdrawal'},
    ]
    return render(request, 'transaction_details.html', {'transactions': transactions})
