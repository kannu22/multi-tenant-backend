
from django.contrib import admin
from .models import Vendor, CustomUser, Product, Order, OrderItem
from django.contrib.auth.admin import UserAdmin
@admin.register(Vendor)
class VendorAdmin(admin.ModelAdmin):
    list_display = ('name','contact_email','domain')

@admin.register(CustomUser)
class CustomUserAdmin(UserAdmin):
    fieldsets = UserAdmin.fieldsets + (
        (None, {'fields': ('role','vendor')}),
    )

admin.site.register(Product)
admin.site.register(Order)
admin.site.register(OrderItem)
