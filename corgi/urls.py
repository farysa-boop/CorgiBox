from django.urls import path
from . import views

app_name = 'corgi'

urlpatterns = [
    path('', views.index, name='index'),
    path('about/', views.about, name='about'),
    path('products/', views.products, name='products'),
    path('partners/', views.partners, name='partners'),
    path('api/locations/', views.LocationListAPIView.as_view(), name='api-locations'),
    path('api/products/', views.ProductListAPIView.as_view(), name='api-products')
]
