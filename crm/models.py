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


class Contract(models.Model):
    """Contrat proposé à un client pour l'organisation d'un événement."""
    client = models.ForeignKey(
        Client,
        on_delete=models.PROTECT,
        related_name='contracts',
    )
    sales_contact = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='contracts',
    )
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    payment_due = models.DateTimeField()
    is_signed = models.BooleanField(default=False)
    date_created = models.DateTimeField(auto_now_add=True)
    date_updated = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Contrat {self.pk} - {self.client.company_name}"


class Event(models.Model):
    """Événement organisé à la suite d'un contrat signé."""
    name = models.CharField(max_length=100)
    client = models.ForeignKey(
        Client,
        on_delete=models.PROTECT,
        related_name='events',
    )
    contract = models.OneToOneField(
        Contract,
        on_delete=models.PROTECT,
        related_name='event',
    )
    support_contact = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='events',
    )
    event_status = models.ForeignKey(
        EventStatus,
        on_delete=models.PROTECT,
        related_name='events',
    )
    attendees = models.PositiveIntegerField()
    event_date = models.DateTimeField()
    notes = models.TextField(blank=True)
    date_created = models.DateTimeField(auto_now_add=True)
    date_updated = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.name} ({self.event_date:%d/%m/%Y})"