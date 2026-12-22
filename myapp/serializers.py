from rest_framework import serializers
from.models import Category,FoodDetails

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model=Category
        fields="__all__"

class FoodDetailsSerializer(serializers.ModelSerializer):
    class Meta:
        model=FoodDetails
        fields="__all__"