from django.contrib import admin
from contacts.models import Contacts

@admin.register(Contacts)
class ContactsList(admin.ModelAdmin):
    list_display = ['id']

