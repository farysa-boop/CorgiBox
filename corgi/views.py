from django.shortcuts import render
from .models import Location
from .models import Product

from rest_framework.generics import ListAPIView
from .serializers import LocationSerializer
from .serializers import ProductSerializer

def index(request):
    locations = Location.objects.filter(is_active=True)
    return render(request, 'corgi/index.html', {
        'locations': locations,
    })

def about(request):
    return render(request, 'corgi/about.html')


def products(request):
    return render(request, 'corgi/products.html')

def partners(request):
    return render(request, 'corgi/partners.html')


class LocationListAPIView(ListAPIView):
    queryset = Location.objects.filter(is_active=True)
    serializer_class = LocationSerializer

class ProductListAPIView(ListAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer