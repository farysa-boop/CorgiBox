from rest_framework import serializers
from .models import Location
from .models import Product

class LocationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Location
        fields = [
            'name',
            'address',
            'floor',
            'description',
            'latitude',
            'longitude',
            'photo'
        ]

class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = [
            'name',
            'description',
            'price',
            'photo',
        ]