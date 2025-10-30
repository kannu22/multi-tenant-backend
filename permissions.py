
from rest_framework import permissions

class IsStoreOwner(permissions.BasePermission):
    def has_permission(self, request, view):
        return getattr(request.user, 'role', None) == 'STORE_OWNER' or request.user.is_superuser

class IsStaff(permissions.BasePermission):
    def has_permission(self, request, view):
        return getattr(request.user, 'role', None) == 'STAFF' or request.user.is_superuser

class IsCustomer(permissions.BasePermission):
    def has_permission(self, request, view):
        return getattr(request.user, 'role', None) == 'CUSTOMER' or request.user.is_superuser

class IsSameVendor(permissions.BasePermission):
    message = 'Object does not belong to your tenant.'
    def has_object_permission(self, request, view, obj):
        user_vendor = getattr(request.user, 'vendor', None)
        if request.user.is_superuser:
            return True
        if hasattr(obj, 'vendor'):
            return obj.vendor == user_vendor
        return True
