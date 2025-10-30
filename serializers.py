
from rest_framework import serializers
from .models import Vendor, CustomUser, Product, Order, OrderItem
from django.contrib.auth import get_user_model

class VendorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Vendor
        fields = '__all__'

class UserSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, required=False)
    class Meta:
        model = get_user_model()
        fields = ('id','username','email','password','role','vendor','first_name','last_name')

class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = '__all__'
        read_only_fields = ('vendor','created_by')

class OrderItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = OrderItem
        fields = '__all__'

class OrderSerializer(serializers.ModelSerializer):
    items = OrderItemSerializer(source='orderitem_set', many=True, required=False)
    class Meta:
        model = Order
        fields = ('id','vendor','customer','items','total','status','assigned_staff','created_at')
        read_only_fields = ('vendor','customer','total','created_at')
