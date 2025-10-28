from django.db import models
from django.contrib.auth.models import User


# Model Formation (Question 5)
class Formation(models.Model):
    intitule = models.CharField(max_length=100)
    description = models.TextField()
    responsable = models.OneToOneField(
        User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="responsable",
    )

    def __str__(self):
        return self.intitule


# Model UE (Question 7)
class UE(models.Model):
    titre = models.CharField(max_length=100)
    description = models.TextField()
    cm = models.IntegerField()  # Heures de cm
    td = models.IntegerField()  # Heures de td
    tp = models.IntegerField()  # Heures de tp
    credits = models.DecimalField(max_digits=4, decimal_places=2)  # Nombre d'ECTS
    formations = models.ManyToManyField(Formation, related_name="ues")
    responsables = models.ManyToManyField(User, related_name="ue_responsables")

    def __str__(self):
        return self.titre
