from rest_framework import serializers
from .models import Comment
from products.models import Product

class CommentProductSerializer(serializers.ModelSerializer):
    class Meta:
        model=Product
        fields=["id","name","slug"]

class CommentSerialzer(serializers.ModelSerializer):
    user=serializers.SerializerMethodField()
    Product=CommentProductSerializer(read_only=True)

    class Meta:
        model=Comment
        fields=["id","rating","description","active","created","update","product","user"]
        extra_kwargs={'product':{'read_only':True}}

        def get_user(id,obj):
            return obj.user.username if obj.user else None