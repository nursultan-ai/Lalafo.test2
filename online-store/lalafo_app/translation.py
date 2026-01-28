from .models import Category,Products
from modeltranslation.translator import TranslationOptions,register

@register(Category)
class CategoryTranslationOptions(TranslationOptions):
    fields = ('category_name',)

@register(Products)
class ProductsTranslationOptions(TranslationOptions):
    fields = ('product_name', 'description')