from django.db import models
from django.conf import settings


class city(models.Model):
    name=models.CharField(max_length=50,unique=True)
    def __str__(self):
        return f"{self.name}"


ADDRESS_TYPE=(
    ('home',"ev"),
    ("work","işyeri"),
    ('billing', 'Faturalandırma'),
('shipping', 'Kargo'),
)

class Adres(models.Model):
    user=models.ForeignKey(settings.AUTH_USER_MODEL,related_name="Address",on_delete=models.CASCADE)
    fullname=models.CharField(max_length=50)
    phone=models.CharField(20)
    adres_line=models.CharField(255)
    bölge=models.CharField(max_length=100,blank=True,null=True)
    city=models.ForeignKey(city,related_name="Address" ,on_delete=models.PROTECT)
    street=models.CharField(max_length=50)
    posta_code=models.CharField(20)
    aderes_type=models.CharField(max_length=50,choices=ADDRESS_TYPE,default="hone")
    is_default=models.BooleanField(default=False)
    created=models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.fullname} -{self.adres_line},{self.city}"

    class Meta:
        ordering=["-created"]
