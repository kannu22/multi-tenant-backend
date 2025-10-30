0
.0
from rest_framework import viewsets, status, generics, permissions
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import Vendor, Product, Order, OrderItem
from .serializers import VendorSerializer, ProductSerializer, OrderSerializer, UserSerializer, OrderItemSerializer
from django.contrib.auth import get_user_model
from rest_framework_simplejwt.views import TokenObtainPairView
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer
from .permissions import IsStoreOwner, IsStaff, IsSameVendor
from django.db import transaction

User = get_user_model()

class CustomTokenObtainPairSerializer(TokenObtainPairSerializer):
    @classmethod
    def get_token(cls, user):
        token = super().get_token(user)
        token['role'] = user.role
        token['tenant_id'] = user.vendor.id if user.vendor else None
        return token

class CustomTokenObtainPairView(TokenObtainPairView):
    serializer_class = CustomTokenObtainPairSerializer

class RegisterView(generics.CreateAPIView):
    serializer_class = UserSerializer
    permission_classes = (permissions.AllowAny,)
    def create(self, request, *args, **kwargs):
        data = request.data.copy()
        password = data.pop('password', None)
        serializer = self.get_serializer(data=data)
        serializer.is_valid(raise_exception=True)
        user = User.objects.create_user(
            username=serializer.validated_data['username'],
            email=serializer.validated_data.get('email',''),
            password=password
        )
        user.role = serializer.validated_data.get('role','CUSTOMER')
        vendor = serializer.validated_data.get('vendor', None)
        if vendor:
            user.vendor_id = vendor if isinstance(vendor, int) else getattr(vendor,'id', vendor)
        user.save()
        return Response(UserSerializer(user).data, status=status.HTTP_201_CREATED)

class VendorViewSet(viewsets.ModelViewSet):
    queryset = Vendor.objects.all()
    serializer_class = VendorSerializer
    permission_classes = [permissions.IsAuthenticated, IsStoreOwner|permissions.IsAdminUser]
    def get_queryset(self):
        if self.request.user.is_superuser:
            return Vendor.objects.all()
        return Vendor.objects.filter(id=self.request.user.vendor_id)

class ProductViewSet(viewsets.ModelViewSet):
    serializer_class = ProductSerializer
    queryset = Product.objects.all()
    permission_classes = [permissions.IsAuthenticated, IsStoreOwner]

    def perform_create(self, serializer):
        serializer.save(
            vendor=self.request.user.vendor,
            created_by=self.request.user
        )

    
class OrderViewSet(viewsets.ModelViewSet):
    serializer_class = OrderSerializer
    queryset = Order.objects.all()

    def create(self, request, *args, **kwargs):
        # ✅ Force vendor & customer from logged-in user
        vendor = request.user.vendor
        customer = request.user

        product_id = request.data.get("product")
        quantity = int(request.data.get("quantity", 1))

        if not vendor:
            return Response({"error": "User is not assigned to a vendor"}, status=400)

        try:
            product = Product.objects.get(id=product_id, vendor=vendor)
        except Product.DoesNotExist:
            return Response({"error": "Product does not exist or does not belong to this vendor"}, status=404)

        # ✅ Create order entry
        order = Order.objects.create(
            vendor=vendor,
            customer=customer,
            total=product.price * quantity
        )

        # ✅ Create order item entry
        OrderItem.objects.create(
            order=order,
            product=product,
            quantity=quantity,
            price=product.price
        )

        serializer = OrderSerializer(order)
        return Response(serializer.data, status=status.HTTP_201_CREATED)