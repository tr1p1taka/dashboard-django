from django import forms
from .models import Stat

class StatForm(forms.ModelForm):
    class Meta:
        model = Stat
        fields = ['label', 'value']