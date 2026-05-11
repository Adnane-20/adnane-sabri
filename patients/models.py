from django.db import models


class Medecin(models.Model):
    nom = models.CharField(max_length=100)
    prenom = models.CharField(max_length=100)
    specialite = models.CharField(max_length=100)
    matricule = models.CharField(max_length=50)

    def __str__(self):
        return self.prenom + ' ' + self.nom


class Maladie(models.Model):
    nom_pathologie = models.CharField(max_length=150)
    description = models.TextField()
    gravite = models.CharField(max_length=50)

    def __str__(self):
        return self.nom_pathologie


class Patient(models.Model):
    nom = models.CharField(max_length=100)
    prenom = models.CharField(max_length=100)
    maladie = models.ForeignKey(Maladie, on_delete=models.CASCADE)
    medecin_assigne = models.ForeignKey(Medecin, on_delete=models.CASCADE)
    date_visite = models.DateField()

    def __str__(self):
        return self.prenom + ' ' + self.nom


class Consultation(models.Model):
    patient = models.ForeignKey(Patient, on_delete=models.CASCADE)
    medecin = models.ForeignKey(Medecin, on_delete=models.CASCADE)
    maladie = models.ForeignKey(Maladie, on_delete=models.CASCADE)
    date_consultation = models.DateField()
    observation = models.TextField()

    def __str__(self):
        return self.patient.prenom + ' ' + self.patient.nom + ' - ' + str(self.date_consultation)
