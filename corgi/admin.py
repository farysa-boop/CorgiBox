from django.contrib import admin
from django import forms
from .models import Location, Help, Donation, SiteSettings, Application


# ЛОКАЦИИ (с картой)

class LocationForm(forms.ModelForm):
    class Meta:
        model = Location
        fields = '__all__'
        widgets = {
            'latitude': forms.HiddenInput(attrs={'id': 'id_latitude'}),
            'longitude': forms.HiddenInput(attrs={'id': 'id_longitude'}),
        }


@admin.register(Location)
class LocationAdmin(admin.ModelAdmin):
    form = LocationForm
    list_display = ['name', 'floor', 'is_active', 'order']
    list_editable = ['order', 'is_active']
    list_filter = ['is_active']
    search_fields = ['name', 'address']

    fieldsets = (
        ('Основная информация', {
            'fields': ('name', 'address', 'floor', 'description', 'photo')
        }),
        ('📍 Координаты (кликните на карту)', {
            'fields': ('latitude', 'longitude'),
        }),
        ('Время работы', {
            'fields': ('opening_time', 'closing_time')
        }),
        ('Настройки', {
            'fields': ('is_active', 'order')
        }),
    )

    change_form_template = 'admin/corgi/location/change_form.html'

    class Media:
        css = {
            'all': (
                'https://unpkg.com/leaflet@1.9.4/dist/leaflet.css',
            )
        }
        js = (
            'https://unpkg.com/leaflet@1.9.4/dist/leaflet.js',
        )




# ПОДДЕРЖКА

@admin.register(Help)
class HelpAdmin(admin.ModelAdmin):
    list_display = ['date', 'what_happened', 'address', 'phone']
    list_filter = ['what_happened', 'date']
    search_fields = ['address__name', 'phone']
    readonly_fields = ['date']
    ordering = ['-date']



# ПОЖЕРТВОВАНИЯ


@admin.register(Donation)
class DonationAdmin(admin.ModelAdmin):
    list_display = ['date', 'organization', 'amount']
    search_fields = ['organization']
    date_hierarchy = 'date'


# НАСТРОЙКИ САЙТА


@admin.register(SiteSettings)
class SiteSettingsAdmin(admin.ModelAdmin):
    def has_add_permission(self, request):
        return not SiteSettings.objects.exists()

    def has_delete_permission(self, request, obj=None):
        return False


# ЗАЯВКИ

@admin.register(Application)
class ApplicationAdmin(admin.ModelAdmin):
    list_display = ['date', 'name', 'company', 'phone']
    list_filter = ['company']