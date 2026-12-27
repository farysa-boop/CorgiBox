from django.urls import path
from . import views

app_name = 'corgi'

urlpatterns = [
    path('', views.index, name='index'),
    path('about/', views.about, name='about'),
    path('help/', views.help, name='help'),
    path('partners/', views.partners, name='partners'),
    path('api/locations/', views.LocationListAPIView.as_view(), name='api-locations'),
]
