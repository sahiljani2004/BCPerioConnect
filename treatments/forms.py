from django import forms
from .models import Treatment

class TreatmentForm(forms.ModelForm):
    class Meta:
        model = Treatment
        fields = ['name', 'description', 'duration_minutes', 'is_active']
