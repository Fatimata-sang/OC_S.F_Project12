from django.urls import include, path
from rest_framework.routers import DefaultRouter

from .views import ClientViewSet, ContractViewSet, EventStatusViewSet, EventViewSet

router = DefaultRouter()
router.register('clients', ClientViewSet, basename='client')
router.register('contracts', ContractViewSet, basename='contract')
router.register('events', EventViewSet, basename='event')
router.register('event-statuses', EventStatusViewSet, basename='eventstatus')

urlpatterns = [
    path('', include(router.urls)),
]