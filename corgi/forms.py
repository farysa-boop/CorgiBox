from django.forms import ModelForm
from .models import Application
from .models import Help

def normalize_phone(phone):
    for char in ' -()':
        phone = phone.replace(char, '')
    return phone

class ApplicationForm(ModelForm):
    class Meta:
        model = Application
        fields = ['name', 'phone', 'address', 'company']

    def clean_phone(self):
        return normalize_phone(self.cleaned_data['phone'])

class HelpForm(ModelForm):
    class Meta:
        model = Help
        fields = ['what_happened', 'address', 'phone', 'comment']

    def clean_phone(self):
        return normalize_phone(self.cleaned_data['phone'])