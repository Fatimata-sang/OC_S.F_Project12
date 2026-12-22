from django.contrib.auth.models import AbstractUser


class User(AbstractUser):
    """Utilisateur du CRM.

    Le rôle est défini par les groupes Django (Vente, Support).
    L'équipe de gestion correspond aux utilisateurs administrateurs.
    """
    pass