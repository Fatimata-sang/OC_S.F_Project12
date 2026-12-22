from django.conf import settings
from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    """Utilisateur du CRM.

    Le rôle est défini par les groupes Django (Vente, Support).
    L'équipe de gestion correspond aux utilisateurs administrateurs.
    """
    pass


class EventStatus(models.Model):
    """Statut d'un événement (ex. : Prévu, En cours, Terminé)."""
    label = models.CharField(max_length=50, unique=True)

    class Meta:
        verbose_name = "statut d'événement"
        verbose_name_plural = "statuts d'événement"

    def __str__(self):
        return self.label