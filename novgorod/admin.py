from django.contrib import admin
from novgorod.models import Novgorod

@admin.register(Novgorod)
class NovgorodList(admin.ModelAdmin):
    list_display = ['id']

