from django.contrib import admin
from .models import Medecin, Maladie, Patient, Consultation


@admin.register(Medecin)
class MedecinAdmin(admin.ModelAdmin):
    list_display = ('nom', 'prenom', 'specialite', 'matricule')
    search_fields = ('nom', 'prenom', 'specialite', 'matricule')


@admin.register(Maladie)
class MaladieAdmin(admin.ModelAdmin):
    list_display = ('nom_pathologie', 'gravite')
    search_fields = ('nom_pathologie', 'gravite')


@admin.register(Patient)
class PatientAdmin(admin.ModelAdmin):
    list_display = ('nom', 'prenom', 'maladie', 'medecin_assigne', 'date_visite')
    search_fields = ('nom', 'prenom')
    list_filter = ('maladie', 'medecin_assigne', 'date_visite')


@admin.register(Consultation)
class ConsultationAdmin(admin.ModelAdmin):
    list_display = ('patient', 'medecin', 'maladie', 'date_consultation')
    search_fields = ('patient__nom', 'patient__prenom')
    list_filter = ('medecin', 'maladie', 'date_consultation')
