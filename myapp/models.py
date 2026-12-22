from django.db import models
class Category(models.Model):
    category_name=models.CharField(max_length=100)
    def __str__(self):
        return self.category_name

class FoodDetails(models.Model):
    food_name=models.CharField(max_length=100)
    food_price=models.DecimalField(max_digits=10,decimal_places=2)
    food_quantity=models.IntegerField()
    category=models.ForeignKey(Category,on_delete=models.CASCADE)
    def __str__(self):
        return self.food_name
# Create your models here.
