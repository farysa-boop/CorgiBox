from django.forms import ModelForm
from .models import Application
from .models import Help

class ApplicationForm(ModelForm):
    class Meta:
        model = Application
        fields = ['name', 'phone', 'address', 'company']

class HelpForm(ModelForm):
    class Meta:
        model = Help
        fields = ['what_happened', 'address', 'phone', 'comment']