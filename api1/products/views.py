from django.shortcuts import render
from .models import Product
from .serializers import ProductSerializer
from rest_framework import generics 
from rest_framework.permissions import IsAuthenticated,IsAdminUser

#urun listeleme işlemi için listview kullanıyoruz
class ProductListView(generics.ListAPIView):
    queryset=Product.objects.all()
    serializer_class=ProductSerializer
    permission_classes=[IsAuthenticated]

#urun ekleme işlemi için createview kullanıyoruz
class ProductsCreateView(generics.CreateAPIView):
    queryset=Product.objects.all()
    serializer_class=ProductSerializer
    permission_classes=[IsAdminUser]

#urun güncelleme işlemi için updateview kullanıyoruz
class ProductUpdateView(generics.UpdateAPIView):
    queryset=Product.objects.all()
    serializer_class=ProductSerializer
    permission_classes=[IsAdminUser]
#urun silme işlemi için deleteview kullanıyoruz
class ProductDeleteView(generics.DestroyAPIView):
    queryset=Product.objects.all()
    serializer_class=ProductSerializer
    permission_classes=[IsAdminUser]