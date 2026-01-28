from django.db import models
from phonenumber_field.modelfields import PhoneNumberField

class Category(models.Model):
        category_name=models.CharField(max_length=30,unique=True)
        category_image= models.ImageField(upload_to='cat_image')

        def __str__(self):
                return f'Категориянын аты:{self.category_name}'

class Products(models.Model):
        product_name=models.CharField(max_length=60)
        price =models.DecimalField(max_digits=10, decimal_places=2)
        owner=models.CharField(max_length=50)
        phone_number=PhoneNumberField()
        product_type=models.BooleanField(null=True, blank=True)
        description=models.TextField()
        created_date=models.DateField(auto_now=True)
        image=models.ImageField(null=True,blank=True)
