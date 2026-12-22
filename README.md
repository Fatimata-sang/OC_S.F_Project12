# Epic Events CRM

CRM interne sécurisé pour Epic Events (Django, Django REST Framework, PostgreSQL).

## Installation

1. Cloner le dépôt
2. Créer et activer un environnement virtuel : `python -m venv venv`
3. Installer les dépendances : `pip install -r requirements.txt`
4. Copier `.env.example` vers `.env` et renseigner les valeurs
5. Appliquer les migrations : `python manage.py migrate`
6. Lancer le serveur : `python manage.py runserver`