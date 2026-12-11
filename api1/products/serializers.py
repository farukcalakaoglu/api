from rest_framework import serializers
from .models import Product

class ProductSerializer(serializers.ModelSerializer):
 
 class Meta:
  model =Product
  fields=['id','name','description','price','stock','category','Ishome']

 def validate_name(self,value):
  if len(value.strip())<3:
   raise serializers.ValidationError(" ürün adı en az 3 harfli olmalıdır.")
  return value
 def validate_price(self,value):
   if value<=0:
    raise serializers.ValidationError("ürün fiyatı 0dan büyük olmalıdır")

   return value

 def validate_stock(self,value):
    if value<0:
     raise serializers.ValidationError("Ürün stoğu 0'dan büyük olmalıdır.")
    return value

 def validate_slug(self,value):
  if self.isinstance is None:
   if Product.objects.filter(slug=value).exists():
    raise serializers.ValidationError("slug benzersiz olmalıdır.")
  else:
    if Product.objects.filter(slug=value).exclude(pk=self.instance.pk).exists():
     raise serializers.ValidationError("slug benzersiz olmalıdır.")