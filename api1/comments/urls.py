from django.urls import path
from .views import CommentCreate,CommentList,Commentgenelleme,AdminCommentList,AdminGenelleme



urlpatterns = [
    
path("product/<int:pk>",CommentList.as_view(),name="yorumlis"),
path("<int:product_id>/create",CommentCreate.as_view(),name="yorum olusutur"),
path("<int:pk>",Commentgenelleme.as_view(),name="yorum genel düzenle"),
path("admin",AdminCommentList.as_view(),name="admin comment"),
path("admin/<int:pk>",AdminGenelleme.as_view(),name="admin genel düzenleme")

]