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

    class Client(models.Model):
        """Entreprise cliente ou prospect suivi par l'équipe de vente."""
        first_name = models.CharField(max_length=25)
        last_name = models.CharField(max_length=25)
        email = models.EmailField(max_length=100, unique=True)
        phone = models.CharField(max_length=20, blank=True)
        mobile = models.CharField(max_length=20, blank=True)
        company_name = models.CharField(max_length=250)
        is_prospect = models.BooleanField(default=True)
        date_created = models.DateTimeField(auto_now_add=True)
        date_updated = models.DateTimeField(auto_now=True)
        sales_contact = models.ForeignKey(
            settings.AUTH_USER_MODEL,
            on_delete=models.SET_NULL,
            null=True,
            blank=True,
            related_name='clients',
        )

        def __str__(self):
            return f"{self.company_name} ({self.first_name} {self.last_name})"