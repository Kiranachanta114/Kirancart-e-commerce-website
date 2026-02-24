from django.db import models
from django.contrib.auth.models import User
# Category
class Category(models.Model):
    name = models.CharField(max_length=100)
    slug = models.SlugField(unique=True)

    def __str__(self):
        return self.name


# Subcategory
class SubCategory(models.Model):
    category = models.ForeignKey(Category,on_delete=models.CASCADE,related_name="subcategories")
    name = models.CharField(max_length=100)
    slug = models.SlugField(unique=True)

    def __str__(self):
        return self.name


# Product
class Product(models.Model):
    subcategory = models.ForeignKey(SubCategory,on_delete=models.CASCADE,related_name="products")
    name = models.CharField(max_length=200)
    slug = models.SlugField(unique=True)
    description = models.TextField()
    price = models.FloatField()
    stock = models.IntegerField()
    image = models.ImageField(upload_to="products/")

    def __str__(self):
        return self.name
    
class Order(models.Model):
    name = models.CharField(max_length=200)
    address = models.TextField()
    phone = models.CharField(max_length=15)
    total = models.FloatField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name
    


class Order(models.Model):
    STATUS_CHOICES = [
        ("Processing", "Processing"),
        ("Shipped", "Shipped"),
        ("Delivered", "Delivered"),
    ]

    user = models.ForeignKey(User,
                              on_delete=models.CASCADE,
                              null=True,
                              blank=True)

    name = models.CharField(max_length=200)
    address = models.TextField()
    phone = models.CharField(max_length=15)
    total = models.FloatField()

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default="Processing"
    )

    created_at = models.DateTimeField(auto_now_add=True)


class OrderItem(models.Model):
    order = models.ForeignKey(Order,
                               on_delete=models.CASCADE,
                               related_name="items")

    product = models.ForeignKey(Product,
                                 on_delete=models.CASCADE)

    quantity = models.IntegerField()
    price = models.FloatField()

    def __str__(self):
        return f"{self.product.name} ({self.quantity})"

class Wishlist(models.Model):
    user = models.ForeignKey(User,
                              on_delete=models.CASCADE)

    product = models.ForeignKey(Product,
                                 on_delete=models.CASCADE)

    def __str__(self):
        return f"{self.user.username} - {self.product.name}"

class Review(models.Model):
    product = models.ForeignKey(Product,
                                 on_delete=models.CASCADE,
                                 related_name="reviews")

    user = models.ForeignKey(User,
                              on_delete=models.CASCADE)

    rating = models.IntegerField()  # 1 to 5 stars
    comment = models.TextField()

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.product.name} - {self.rating}⭐"
