from django.shortcuts import render
from .models import Location
from .models import Product

from rest_framework.generics import ListAPIView
from .serializers import LocationSerializer
from .serializers import ProductSerializer

def index(request):
    locations = Location.objects.filter(is_active=True)

    # Данные для карты: передаём в шаблон через json_script
    locations_data = [
        {
            'name': loc.name,
            'address': loc.address,
            'floor': loc.floor,
            'description': loc.description,
            'lat': loc.latitude,
            'lng': loc.longitude,
            'opening_time': loc.opening_time.strftime('%H:%M') if loc.opening_time else '',
            'closing_time': loc.closing_time.strftime('%H:%M') if loc.closing_time else '',
            'photo': loc.photo.url if loc.photo else '',
        }
        for loc in locations
    ]

    return render(request, 'corgi/index.html', {
        'locations': locations,
        'locations_data': locations_data,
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