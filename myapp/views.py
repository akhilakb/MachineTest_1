from django.shortcuts import render
from .serializers import CategorySerializer,FoodDetailsSerializer
from.models import Category,FoodDetails
from rest_framework.response import Response
from rest_framework.decorators import api_view

@api_view(["GET"])
def available_foods(request):
    food_obj=FoodDetails.objects.all()
    foodserializer_obj=FoodDetailsSerializer(food_obj,many=True)
    food_json_data=foodserializer_obj.data
    return(food_json_data)

@api_view(["GET"])
def single_food(request,id):
    food_obj=FoodDetails.objects.get(id=id)
    foodserializer_obj=FoodDetailsSerializer(food_obj,many=False)
    food_json_data=foodserializer_obj.data
    return(food_json_data)

@api_view(["POST"])
def add_food(request):
    print(request.data)
    foodserializer_obj=FoodDetailsSerializer(data=request.data)
    print(foodserializer_obj.is_valid())
    if foodserializer_obj.is_valid():
        foodserializer_obj.save()
        return Response("New Food Item Added Successfully!!!")
    return Response(foodserializer_obj.errors)

@api_view(["Delete"])
def delete_food(request,id):
    food_obj=FoodDetails.objects.get(id=id)
    food_obj.delete()
    return Response("Food Item deleted")

# # Create your views here.
