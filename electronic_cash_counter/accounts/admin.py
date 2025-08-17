from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import CustomUser

class CustomUserAdmin(UserAdmin):
    model = CustomUser
    list_display = ('username', 'email', 'user_type', 'is_staff', 'is_active')
    list_filter = ('user_type', 'is_staff', 'is_active')
    fieldsets = UserAdmin.fieldsets + (
        (None, {'fields': ('user_type',)}),
    )
    add_fieldsets = UserAdmin.add_fieldsets + (
        (None, {'fields': ('user_type',)}),
    )

admin.site.register(CustomUser, CustomUserAdmin)


from .models import ChequeBookRequest

@admin.register(ChequeBookRequest)
class ChequeBookRequestAdmin(admin.ModelAdmin):
    list_display = ['account', 'number_of_leaves', 'status', 'request_date', 'issued_date']
    list_filter = ['status']
    search_fields = ['account__account_number']

from .models import StopPaymentRequest

@admin.register(StopPaymentRequest)
class StopPaymentRequestAdmin(admin.ModelAdmin):
    list_display = ('user', 'account_number', 'cheque_number', 'reason', 'date_requested')
    list_filter = ('date_requested',)
    search_fields = ('account_number', 'cheque_number', 'user__username')

    @admin.action(description='Approve selected stop payment requests')
    def approve_requests(self, request, queryset):
        queryset.update(status='approved')

    @admin.action(description='Reject selected stop payment requests')
    def reject_requests(self, request, queryset):
        queryset.update(status='rejected')