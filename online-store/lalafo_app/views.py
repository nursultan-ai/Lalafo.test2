
from .models import Category,Products
from .serializer import CategorySerializer,ProductsSerializer
from rest_framework import viewsets,permissions
from django_filters.rest_framework import DjangoFilterBackend
from .filters import ProductsFilter
from rest_framework.filters import SearchFilter,OrderingFilter
from .pagination import CategoryPagination, ProductsPagination


class CategoryViewSet(viewsets.ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    pagination_class = CategoryPagination


class ProductsViewSet(viewsets.ModelViewSet):
    queryset = Products.objects.all()
    serializer_class = ProductsSerializer
    filter_backends = [DjangoFilterBackend,SearchFilter,OrderingFilter]
    filterset_class = ProductsFilter
    search_fields = ['product_name']
    ordering_fields = ['price']
    pagination_class = ProductsPagination
    permission_classes = [permissions.IsAuthenticated]