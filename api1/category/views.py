from django.shortcuts import render
from rest_framework import generics
from .models import Category
from .serializers import CategorySerializer 
from rest_framework import status
from rest_framework.permissions import IsAuthenticated,IsAdminUser
#category list view
class CategoryListView(generics.ListAPIView):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    permission_classes=[IsAuthenticated]

#category detail view
class CategoryDetailView(generics.RetrieveAPIView):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    permission_classes=[IsAuthenticated]

class AdminCategoryListCreateView(generics.ListCreateAPIView):
    queryset=Category.objects.all()
    serializer_class=CategorySerializer
    permission_classes=[IsAdminUser]

    def get_serializer_class(self):
        if self.request.method=="POST":
            return CategorySerializer
        return CategorySerializer


class AdminCategoryDetailUpdateDeleteView(generics.RetrieveUpdateDestroyAPIView):
    queryset=Category.objects.all()
    serializer_class=CategorySerializer
    permission_classes=[IsAdminUser]

    def destroy(self, request, *args, **kwargs):
        Category=self.get_object()
        if category.prducts.exists():
            return response(
                {"detail":"bu kategoriyr bağlı ürünler var silemezsin"},status=status.HTTP_400_BAD_REQUEST
            )

        return super().destory(request,*args,**kwargs)

