from django.shortcuts import render
from serializers import CategorySerializer,FoodDetailsSerializer
from.models import Category,FoodDetails
from rest_framework.response import Response
from rest_framework.decorators import api_view


# Create your views here.
