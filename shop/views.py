from rest_framework import viewsets 
from .models import Product, Category, Order 
from .serializers import ProductSerializer, CategorySerializer, OrderSerializer 
from rest_framework.permissions import IsAuthenticated
from rest_framework import filters  

class ProductViewSet(viewsets.ModelViewSet): 
    queryset = Product.objects.all() 
    serializer_class = ProductSerializer 

 
class CategoryViewSet(viewsets.ModelViewSet): 
    queryset = Category.objects.all() 
    serializer_class = CategorySerializer 
 
 
class OrderViewSet(viewsets.ModelViewSet): 
    queryset = Order.objects.all() 
    serializer_class = OrderSerializer 

class OrderViewSet(viewsets.ModelViewSet): 
    queryset = Order.objects.all() 
    serializer_class = OrderSerializer
    permission_classes = [IsAuthenticated]

class ProductViewSet(viewsets.ModelViewSet): 
    queryset = Product.objects.all() 
    serializer_class = ProductSerializer 
    filter_backends = [filters.OrderingFilter, filters.SearchFilter] 
    ordering_fields = ['price', 'name'] 
    search_fields = ['name', 'description'] 