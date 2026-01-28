from django_filters import FilterSet
from .models import Products


class ProductsFilter(FilterSet):
    class Meta:
        model = Products
        fields = {
        'product_type': ['exact'],
         'price' : ['gt','lt']

        }
