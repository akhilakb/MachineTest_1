from django.db import models
class Category(models.Model):
    category_name=models.CharField(max_length=100)

# class FoodDetails(models.Model):
#     food_name=models.CharField(max_length=100)
#     food_price=models.DecimalField(max_digits=10,decimal_places=2)
#     food_quantity=models.IntegerField()
# # Create your models here.
