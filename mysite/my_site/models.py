from django.db import models

class Category(models.Model):
     category_name = models.CharField (max_length= 50, unique= True)
     category_image = models.ImageField(upload_to='cat_images', blank= True )
     def __str__(self):
         return self.category_name

class Product(models.Model):
    category = models.ForeignKey (Category, on_delete=models.CASCADE)
    produkt_name = models.CharField (max_length= 50, unique= True)
    price = models.PositiveIntegerField()
    descripition = models.TextField ()
    product_date= models.DateTimeField (auto_now_add= True)
    imeage = models.ImageField(null=True, blank=True)

