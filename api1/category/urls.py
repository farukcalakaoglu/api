from django.urls import path
from .views import CategoryListView, CategoryDetailView ,AdminCategoryDetailUpdateDeleteView,AdminCategoryListCreateView
urlpatterns = [ 
    path('', CategoryListView.as_view(), name='category-list'),
    path('<int:pk>', CategoryDetailView.as_view(), name='category-detail'),
    path("admin/",AdminCategoryListCreateView.as_view(),name="AdminCategoryListCreateView"),
    path("admin/<int:pk>",AdminCategoryDetailUpdateDeleteView.as_view(),name="AdminCategoryDetailUpdateDeleteView")
     
] 