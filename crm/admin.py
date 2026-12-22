from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from .models import Client, Contract, Event, EventStatus, User

admin.site.register(User, UserAdmin)


@admin.register(EventStatus)
class EventStatusAdmin(admin.ModelAdmin):
    list_display = ('id', 'label')


@admin.register(Client)
class ClientAdmin(admin.ModelAdmin):
    list_display = ('company_name', 'last_name', 'email', 'is_prospect', 'sales_contact')
    list_filter = ('is_prospect', 'sales_contact')
    search_fields = ('company_name', 'last_name', 'email')


@admin.register(Contract)
class ContractAdmin(admin.ModelAdmin):
    list_display = ('id', 'client', 'sales_contact', 'amount', 'is_signed', 'payment_due')
    list_filter = ('is_signed',)
    search_fields = ('client__company_name',)


@admin.register(Event)
class EventAdmin(admin.ModelAdmin):
    list_display = ('name', 'client', 'event_date', 'event_status', 'support_contact')
    list_filter = ('event_status', 'support_contact')
    search_fields = ('name', 'client__company_name')