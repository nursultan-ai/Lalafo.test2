
from .models import Category,Products
from rest_framework import serializers

class CategorySerializer(serializers.ModelSerializer):
    class Meta :
        model = Category
        fields= ['id',"category_name", "category_image"]

class ProductsSerializer(serializers.ModelSerializer):
    class Meta :
        model = Products
        fields= '__all__'