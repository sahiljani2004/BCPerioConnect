from django import forms
from .models import Referral

class ReferralForm(forms.ModelForm):
    class Meta:
        model = Referral
        fields = ['patient_name', 'patient_email', 'reason', 'supporting_file']
