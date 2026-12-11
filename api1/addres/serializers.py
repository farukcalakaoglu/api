from rest_framework import serializers
from .models import Adres,city

class cityserializer(serializers.ModelSerializer):

    class Meta:
        model=city
        fields=["id","name"]


class AdressListSerializer(serializers.ModelSerializer):
    city=serializers.StringRelatedField()
    User=serializers.StringRelatedField()

    class Meta:
        model=Adres
        fields=["id","full_name","bölge","city","address_type","is_default","user","adres_line"]


class AdressDetaySerializer(serializers.models):
    city=serializers.StringRelatedField()

    class Meta:
        model=Adres
        fields=["id","full_name","phone","adres_line","bölge",'city', 'street','postal_code','address_type','is_default']


class AdressSerializer(serializers.ModelSerializer):

    city_id=serializers.PrimaryKeyRelatedField(queryset=city.objects.all(),source="city")
    class Meta:
        model = Adres
        fields = ['full_name','phone','address_line','bölge','city_id', 'street','postal_code','address_type','is_default']
        