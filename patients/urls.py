from django.urls import path
from . import views

urlpatterns = [
    path('', views.liste_patients, name='liste_patients'),
    path('ajouter/', views.ajouter_patient, name='ajouter_patient'),
    path('consultations/', views.liste_consultations, name='liste_consultations'),
    path('consultations/ajouter/', views.ajouter_consultation, name='ajouter_consultation'),
    path('<int:patient_id>/', views.detail_patient, name='detail_patient'),
    path('modifier/<int:patient_id>/', views.modifier_patient, name='modifier_patient'),
    path('supprimer/<int:patient_id>/', views.supprimer_patient, name='supprimer_patient'),
]
