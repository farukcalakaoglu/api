from django.urls import path
from .views import ProductListView,ProductsCreateView,ProductUpdateView,ProductDeleteView


urlpatterns = [
    path('', ProductListView.as_view(), name='Product-list'),
    path('create', ProductsCreateView.as_view(), name='Product-create'),
    path('update/<int:pk>', ProductUpdateView.as_view(), name='Product-update'),
    path('delete/<int:pk>', ProductDeleteView.as_view(), name='Product-delete')

    
]