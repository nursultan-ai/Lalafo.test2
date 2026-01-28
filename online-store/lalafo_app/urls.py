from django.urls import path,include
from rest_framework import routers
from .views import CategoryViewSet,ProductsViewSet

router = routers.DefaultRouter()
router.register(r'category',CategoryViewSet)
router.register(r'products',ProductsViewSet)

urlpatterns = [
   path('',include(router.urls)),
   path('accounts/', include('allauth.urls')),
]
