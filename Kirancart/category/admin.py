from django.contrib import admin
from .models import Order
from .models import Category, SubCategory, Product

admin.site.register(Category)
admin.site.register(SubCategory)
admin.site.register(Product)

admin.site.register(Order)


# Register your models here.
