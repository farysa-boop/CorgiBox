from .models import Location
from .forms import HelpForm

from rest_framework.generics import ListAPIView
from .serializers import LocationSerializer



from django.shortcuts import render, redirect
from django.contrib import messages
from .forms import ApplicationForm

def partners(request):
    if request.method == 'POST':
        form = ApplicationForm(request.POST)      
        if form.is_valid():                       
            form.save()                          
            messages.success(request, 'Спасибо! Мы свяжемся с вами.')
            return redirect('corgi:partners')
    else:
        form = ApplicationForm()                 

    return render(request, 'corgi/partners.html', {'form': form})


def index(request):
    locations = Location.objects.filter(is_active=True)
    return render(request, 'corgi/index.html', {
        'locations': locations,
    })

def about(request):
    return render(request, 'corgi/about.html')


def help(request):
    if request.method == 'POST':
        form = HelpForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Спасибо! Мы скоро ответим.')
            return redirect('corgi:help')
    else:
        form = HelpForm()

    return render(request, 'corgi/help.html', {'form': form})

class LocationListAPIView(ListAPIView):
    queryset = Location.objects.filter(is_active=True)
    serializer_class = LocationSerializer

