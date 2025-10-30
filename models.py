
from django.db import models
from django.contrib.auth.models import AbstractUser

class Vendor(models.Model):
    name = models.CharField(max_length=200)
    contact_email = models.EmailField(blank=True, null=True)
    domain = models.CharField(max_length=200, blank=True, null=True)
    def __str__(self):
        return self.name

class CustomUser(AbstractUser):
    ROLE_CHOICES = (
        ('STORE_OWNER','Store Owner'),
        ('STAFF','Staff'),
        ('CUSTOMER','Customer'),
    )
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='CUSTOMER')
    vendor = models.ForeignKey(Vendor, null=True, blank=True, on_delete=models.CASCADE, related_name='users')
    def __str__(self):
        return f"{self.username} ({self.role})"

class Product(models.Model):
    vendor = models.ForeignKey(Vendor, on_delete=models.CASCADE, related_name='products')
    name = models.CharField(max_length=255)
    description = models.TextField(blank=True)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    created_by = models.ForeignKey('CustomUser', null=True, blank=True, on_delete=models.SET_NULL, related_name='created_products')
    assigned_staff = models.ForeignKey('CustomUser', null=True, blank=True, on_delete=models.SET_NULL, related_name='assigned_products')
    def __str__(self):
        return self.name

class Order(models.Model):
    vendor = models.ForeignKey(Vendor, on_delete=models.CASCADE, related_name='orders')
    customer = models.ForeignKey('CustomUser', null=True, blank=True, on_delete=models.SET_NULL, related_name='orders')
    products = models.ManyToManyField(Product, through='OrderItem')
    total = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    status = models.CharField(max_length=50, default='PLACED')
    assigned_staff = models.ForeignKey('CustomUser', null=True, blank=True, on_delete=models.SET_NULL, related_name='assigned_orders')
    created_at = models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return f"Order {self.id} - {self.vendor}"

class OrderItem(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    def __str__(self):
        return f"{self.product.name} x{self.quantity}"
