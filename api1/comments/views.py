from django.shortcuts import render
from .models import Comment
from .serializers import CommentProductSerializer,CommentSerialzer
# Create your views here.
from rest_framework.permissions import IsAdminUser,IsAuthenticated
from rest_framework.exceptions import ValidationError,PermissionDenied
from rest_framework import generics
class AdminCommentList(generics.ListAPIView):
    serializer_class=CommentSerialzer
    permission_classes=[IsAdminUser]
    queryset=Comment.objects.all().order_by('-update')

    def get_queryset(self):
        queryset=super().get_queryset()
        user_id=self.request.query_params.get("userId")
        if user_id:
            queryset=queryset.filter(user_id=user_id)
        return queryset 


class AdminGenelleme(generics.RetrieveUpdateDestroyAPIView):
    queryset=Comment.objects.all()
    serializer_class=CommentSerialzer
    permission_classes=[IsAdminUser]

class CommentList(generics.ListAPIView):
    serializer_class=CommentSerialzer

    def get_queryset(self):
        product_id=self.kwargs.get("product_id")
        return  Comment.objects.filter(product_id=product_id)

class CommentCreate(generics.CreateAPIView):
    serializer_class=CommentSerialzer
    permission_classes=[IsAuthenticated]

    def perform_create(self, serializer):
        product_id=self.kwargs.get("product_id")
        user=self.user
        existing_comment=Comment.objects.filter(product_id=product_id,user=user)

        if existing_comment.exists():
            raise ValidationError({"message":"yorum yapılamadı"})

        serializer.save(product_id=product_id,user=user)



class Commentgenelleme(generics.RetrieveUpdateDestroyAPIView):
    queryset=Comment.objects.all()
    serializer_class=CommentSerialzer
    permission_classes=[IsAuthenticated]

    def get_queryset(self):

        obj=super().get_object()
        if obj.user!= self.request.user:
            raise PermissionDenied("güncellenem yaplamadı")

        return obj