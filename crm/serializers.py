from rest_framework import serializers

from .models import Client, Contract, Event, EventStatus


class EventStatusSerializer(serializers.ModelSerializer):
    class Meta:
        model = EventStatus
        fields = ['id', 'label']


class ClientSerializer(serializers.ModelSerializer):
    class Meta:
        model = Client
        fields = [
            'id', 'first_name', 'last_name', 'email', 'phone', 'mobile',
            'company_name', 'is_prospect', 'sales_contact',
            'date_created', 'date_updated',
        ]
        read_only_fields = ['date_created', 'date_updated']


class ContractSerializer(serializers.ModelSerializer):
    class Meta:
        model = Contract
        fields = [
            'id', 'client', 'sales_contact', 'amount', 'payment_due',
            'is_signed', 'date_created', 'date_updated',
        ]
        read_only_fields = ['date_created', 'date_updated']

    def validate_amount(self, value):
        if value <= 0:
            raise serializers.ValidationError(
                "Le montant doit être strictement positif."
            )
        return value


class EventSerializer(serializers.ModelSerializer):
    class Meta:
        model = Event
        fields = [
            'id', 'name', 'client', 'contract', 'support_contact',
            'event_status', 'attendees', 'event_date', 'notes',
            'date_created', 'date_updated',
        ]
        read_only_fields = ['date_created', 'date_updated']

    def validate(self, attrs):
        contract = attrs.get('contract', getattr(self.instance, 'contract', None))
        client = attrs.get('client', getattr(self.instance, 'client', None))

        if contract and not contract.is_signed:
            raise serializers.ValidationError(
                "Un événement ne peut être créé que pour un contrat signé."
            )
        if contract and client and contract.client_id != client.id:
            raise serializers.ValidationError(
                "Le client de l'événement doit être celui du contrat."
            )
        return attrs