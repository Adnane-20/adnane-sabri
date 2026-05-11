from django import forms
from .models import Patient, Consultation


class PatientForm(forms.ModelForm):
    class Meta:
        model = Patient
        fields = ['nom', 'prenom', 'maladie', 'medecin_assigne', 'date_visite']
        widgets = {
            'nom': forms.TextInput(attrs={'class': 'form-control'}),
            'prenom': forms.TextInput(attrs={'class': 'form-control'}),
            'maladie': forms.Select(attrs={'class': 'form-control'}),
            'medecin_assigne': forms.Select(attrs={'class': 'form-control'}),
            'date_visite': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
        }


class ConsultationForm(forms.ModelForm):
    class Meta:
        model = Consultation
        fields = ['patient', 'medecin', 'maladie', 'date_consultation', 'observation']
        widgets = {
            'patient': forms.Select(attrs={'class': 'form-control'}),
            'medecin': forms.Select(attrs={'class': 'form-control'}),
            'maladie': forms.Select(attrs={'class': 'form-control'}),
            'date_consultation': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'observation': forms.Textarea(attrs={'class': 'form-control', 'rows': 4}),
        }
