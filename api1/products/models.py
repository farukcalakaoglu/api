from django.db import models
from category.models import Category
# Create your models here.
class Product(models.Model):
    name= models.CharField(max_length=100,help_text="ürün adı")
    description= models.TextField(help_text="ürün açıklaması")
    price=models.DecimalField(max_digits=10,decimal_places=2,help_text="ürün fiyatı")
    stock=models.IntegerField(help_text="ürün stoğu")
    category=models.ForeignKey(Category, on_delete=models.CASCADE, help_text="ürün kategorisi")
    Ishome=models.BooleanField(default=True,help_text="ürün anasayfada gösterilsin mi?")

    def __str__(self):
        return self.name    


