from django.shortcuts import render
from .models import Adres,city
from .serializers import cityserializer,AdressDetaySerializer,AdressListSerializer,AdressSerializer
# Create your views here.
from rest_framework import generics
from rest_framework.permissions import IsAdminUser,IsAuthenticated

class AdresListCreate(generics.ListCreateAPIView):
    permission_classes=[IsAuthenticated]

    def get_serializer(self, *args, **kwargs):
        if self.request.method=="POST":
            return AdressSerializer
        return AdressListSerializer

    def get_queryset(self,user):
        return Adres.objects.filter(user=user)

    def perform_create(self, serializer):
        adress=serializer.save(self.request.user)
        if adress.is_default:
            adress.objects.filter(user=adress.user,is_default=True).update(is_dafult=False)
            adress.is_dafault=True
            adress.save()