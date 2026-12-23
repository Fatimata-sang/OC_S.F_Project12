from rest_framework import viewsets

from .models import Client, Contract, Event, EventStatus
from .serializers import (
    ClientSerializer,
    ContractSerializer,
    EventSerializer,
    EventStatusSerializer,
)


class EventStatusViewSet(viewsets.ModelViewSet):
    queryset = EventStatus.objects.all()
    serializer_class = EventStatusSerializer


class ClientViewSet(viewsets.ModelViewSet):
    queryset = Client.objects.select_related('sales_contact').order_by('id')
    serializer_class = ClientSerializer


class ContractViewSet(viewsets.ModelViewSet):
    queryset = Contract.objects.select_related('client', 'sales_contact').order_by('id')
    serializer_class = ContractSerializer


class EventViewSet(viewsets.ModelViewSet):
    queryset = Event.objects.select_related(
        'client', 'contract', 'support_contact', 'event_status'
    ).order_by('id')
    serializer_class = EventSerializer