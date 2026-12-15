from rest_framework import serializers
from .models import Cartitems,Cart


class CartItemserializer(serializers.ModelSerializer):
    product_name = serializers.CharField(source="product.name", read_only=True)
    product_price = serializers.DecimalField(
        source="product.price",
        max_digits=10,
        decimal_places=2,
        read_only=True,
    )
    total_price = serializers.SerializerMethodField()

    class Meta:
        model = Cartitems
        fields = [
            "id",
            "product",
            "product_name",
            "product_price",
            "quantity",
            "total_price",
        ]

    def get_total_price(self, obj):
        # Cartitems modelinde get_total_price() metodu tanımlıysa onu kullanabilirsin,
        # tanımlı değilse doğrudan çarpma işlemini yap:
        return obj.product.price * obj.quantity
        

class Cartserializer(serializers.ModelSerializer):
        items=CartItemserializer(many=True,read_only=True)
        total_price=serializers.SerializerMethodField()
        user=serializers.StringRelatedField()
        class Meta:
            model=Cart
            fields=["id","user","items","total_price"]

        def get_total_price(self,obj):
                 return obj.get_total_price() 
        
