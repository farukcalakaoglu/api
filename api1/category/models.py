from django.db import models

# Create your models here.
class Category(models.Model):
 name=models.CharField(max_length=100,help_text="Categori adı girin."    )
 description=models.TextField(help_text="Kategori açıklaması girin.")

 def __str__(self):
  return self.name