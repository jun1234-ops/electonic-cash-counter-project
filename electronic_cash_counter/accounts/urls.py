from django.urls import path
from django.contrib.auth import views as auth_views
from . import views
from .views import request_stop_payment
import django.contrib.auth.views

urlpatterns = [
    # Authentication
    path('', views.register_view, name='register'),  # Landing page is register
     path('accounts/login/', auth_views.LoginView.as_view(template_name='account/login.html'), name='login'),
    path('logout/', views.logout_view, name='logout'),

    # Dashboards
    path('dashboard/customer/', views.customer_dashboard, name='customer_dashboard'),
    path('dashboard/dealer/', views.dealer_dashboard, name='dealer_dashboard'),
    path('dashboard/provider/', views.provider_dashboard, name='provider_dashboard'),
    path('dashboard/admin/', views.admin_dashboard, name='admin_dashboard'),
    path('dashboard/admin/add-cashier/', views.add_cashier, name='add_cashier'),
    path('dashboard/admin/cashier-login-details/', views.cashier_login_details, name='cashier_login_details'),
    path('dashboard/admin/transaction-details/', views.transaction_details, name='transaction_details'),

    # Cheque Management
    path('cheque/request/', views.request_cheque_book, name='request-cheque-book'),
    path('cheque/requests/', views.view_cheque_requests, name='cheque-book-requests'),
    path('cheque/approve/<int:pk>/', views.approve_cheque_request, name='approve-cheque-book'),
    path('request-stop-payment/', views.request_stop_payment, name='request_stop_payment'),

    # Stop Payment (Admin)
    path('stop-payments/', views.admin_stop_payment_list, name='admin_stop_payment_list'),
    path('stop-payments/approve/<int:request_id>/', views.approve_stop_payment, name='approve_stop_payment'),
    path('stop-payments/reject/<int:request_id>/', views.reject_stop_payment, name='reject_stop_payment'),

    path('user_login/', views.user_login, name='user_login'),

     # Password reset URLs
    path('password_reset/',
         django.contrib.auth.views.PasswordResetView.as_view(template_name='account/password_reset_form.html'),
         name='password_reset'),
    path('password_reset/done/',
         django.contrib.auth.views.PasswordResetDoneView.as_view(template_name='account/password_reset_done.html'),
         name='password_reset_done'),
    path('reset/<uidb64>/<token>/',
         django.contrib.auth.views.PasswordResetConfirmView.as_view(template_name='account/password_reset_confirm.html'),
         name='password_reset_confirm'),
    path('reset/done/',
         django.contrib.auth.views.PasswordResetCompleteView.as_view(template_name='account/password_reset_complete.html'),
         name='password_reset_complete'),
]
