# alerts/forms.py
from django import forms
from .models import Alert

class AlertForm(forms.ModelForm):
    class Meta:
        model = Alert
        fields = ["title", "description", "lat", "lng", "status"]
        widgets = {
            "title": forms.TextInput(attrs={"class": "input", "placeholder": "Título de la alerta"}),
            "description": forms.Textarea(attrs={"class": "input", "rows": 3, "placeholder": "Describe la situación"}),
            "lat": forms.NumberInput(attrs={"class": "input", "step": "0.000001"}),
            "lng": forms.NumberInput(attrs={"class": "input", "step": "0.000001"}),
            "status": forms.Select(attrs={"class": "input"}),   # <- importante
        }
