from django.urls import path
from .views import AddToCartView, CartDetailView ,UpdateCartItemView,DeleteCartItemView

 
urlpatterns = [
path("",CartDetailView.as_view(),name="Car_detail"),
path("add/",AddToCartView.as_view(),name="Car_add"),
path("update/<int:pk>",UpdateCartItemView.as_view(),name="Car_update"),
path("delete/<int:pk>",DeleteCartItemView.as_view(),name="Car_delete"),

]