from django import forms
from .models import CoffeeRecord

class CoffeeRecordForm(forms.ModelForm):
    class Meta:
        model = CoffeeRecord
        fields = '__all__'
