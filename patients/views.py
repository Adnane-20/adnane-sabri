from django.shortcuts import render, redirect, get_object_or_404
from .models import Patient, Maladie, Medecin, Consultation
from .forms import PatientForm, ConsultationForm


def liste_patients(request):
    recherche = request.GET.get('recherche')
    maladie_id = request.GET.get('maladie')
    medecin_id = request.GET.get('medecin')

    patients = Patient.objects.all().order_by('-date_visite')
    maladies = Maladie.objects.all()
    medecins = Medecin.objects.all()

    if recherche:
        patients = patients.filter(nom__icontains=recherche)

    if maladie_id:
        patients = patients.filter(maladie_id=maladie_id)

    if medecin_id:
        patients = patients.filter(medecin_assigne_id=medecin_id)

    return render(request, 'patients/liste.html', {
        'patients': patients,
        'maladies': maladies,
        'medecins': medecins,
        'recherche': recherche,
        'maladie_selectionnee': maladie_id,
        'medecin_selectionne': medecin_id,
    })


def detail_patient(request, patient_id):
    patient = get_object_or_404(Patient, id=patient_id)
    consultations = Consultation.objects.filter(patient=patient).order_by('-date_consultation')

    return render(request, 'patients/detail.html', {
        'patient': patient,
        'consultations': consultations,
    })


def ajouter_patient(request):
    form = PatientForm(request.POST or None)

    if form.is_valid():
        form.save()
        return redirect('liste_patients')

    return render(request, 'patients/formulaire.html', {
        'form': form,
        'titre_page': 'Ajouter un patient',
    })


def modifier_patient(request, patient_id):
    patient = get_object_or_404(Patient, id=patient_id)
    form = PatientForm(request.POST or None, instance=patient)

    if form.is_valid():
        form.save()
        return redirect('liste_patients')

    return render(request, 'patients/formulaire.html', {
        'form': form,
        'titre_page': 'Modifier un patient',
    })


def supprimer_patient(request, patient_id):
    patient = get_object_or_404(Patient, id=patient_id)

    if request.method == 'POST':
        patient.delete()
        return redirect('liste_patients')

    return render(request, 'patients/confirmer_suppression.html', {'patient': patient})


def ajouter_consultation(request):
    form = ConsultationForm(request.POST or None)

    if form.is_valid():
        form.save()
        return redirect('liste_consultations')

    return render(request, 'patients/formulaire.html', {
        'form': form,
        'titre_page': 'Ajouter une consultation',
    })


def liste_consultations(request):
    consultations = Consultation.objects.all().order_by('-date_consultation')
    return render(request, 'patients/consultations.html', {'consultations': consultations})
