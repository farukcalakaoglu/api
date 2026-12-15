from django.shortcuts import get_object_or_404
from rest_framework import generics, status
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import Cart, Cartitems
from .serializers import CartItemserializer, Cartserializer
from products.models import Product
from rest_framework.exceptions import NotFound

class AddToCartView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request, *args, **kwargs):
        product_id = request.data.get("product_id")
        if not product_id:
            return Response(
                {"error": "product_id is required."},
                status=status.HTTP_400_BAD_REQUEST,
            )

        try:
            quantity = int(request.data.get("quantity", 1))
            if quantity <= 0:
                raise ValueError
        except (TypeError, ValueError):
            return Response(
                {"error": "eklenecek ürün 0'dan küçük olamaz."},
                status=status.HTTP_400_BAD_REQUEST,
            )

        product = get_object_or_404(Product, id=product_id)
        cart, _ = Cart.objects.get_or_create(user=request.user)

        # 1. Önce mevcut sepet kalemini kontrol et ve toplam miktarı hesapla
        existing_item = Cartitems.objects.filter(cart=cart, product=product).first()
        total_quantity = (existing_item.quantity if existing_item else 0) + quantity

        # 2. Sepete eklemeden ÖNCE stok kontrolü yap
        if total_quantity > product.stock:
            return Response(
                {"error": "yetersiz stok miktarı"},
                status=status.HTTP_400_BAD_REQUEST,
            )

        # 3. Stok yeterliyse kaydet
        if existing_item:
            existing_item.quantity = total_quantity
            existing_item.save()
            created = False
        else:
            Cartitems.objects.create(cart=cart, product=product, quantity=quantity)
            created = True

        return Response(
            {"message": "Ürün sepete eklendi."},
            status=status.HTTP_201_CREATED if created else status.HTTP_200_OK,
        )


# En dış seviyede (girintisiz) tanımlanmalı
class CartDetailView(generics.RetrieveAPIView):
    serializer_class = Cartserializer
    permission_classes = [IsAuthenticated]

    def get_object(self):
        cart, created = Cart.objects.get_or_create(user=self.request.user)
        return cart


class UpdateCartItemView(APIView):

    permission_classes = [IsAuthenticated]

    def put(self, request, pk):
        try:
            cart_item = Cartitems.objects.get(
                pk=pk,
                cart__user=request.user
            )
        except Cartitems.DoesNotExist:
            raise NotFound("cart item yok")

        quantity = request.data.get('quantity')
        print(quantity,cart_item.product.stock)

        if quantity >  cart_item.product.stock:

            raise NotFound({"error":"ürün stok miktarından büyük güncelleme yapılamaz"})
        if quantity<=0:
            raise NotFound({"error":"ürün miktarı 0 veya 0'dan küçük olamaz"})
        if quantity is not None:
            cart_item.quantity = quantity
            cart_item.save()
            return Response(
                            {"message": "cart item güncellendi."},
                            status=status.HTTP_200_OK
                        )
          
        else:
            return Response(
                {"error": "ürün miktarı girin"},
                status=status.HTTP_400_BAD_REQUEST
            )


class DeleteCartItemView(APIView):
    permission_classes=[IsAuthenticated]
    def delete(self,request,pk):
        try:
            cart_items=Cartitems.objects.get(pk=pk,cart__user=request.user)
            cart_items.delete()
            return Response({"message":"ürün silindi"},status=status.HTTP_200_OK)
        except Cartitems.DoesNotExist:
            raise NotFound("cart bulunamadı")