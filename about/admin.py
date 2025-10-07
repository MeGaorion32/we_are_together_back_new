from django.contrib import admin
from about.models import About

@admin.register(About)
class AboutList(admin.ModelAdmin):
    list_display = ['id']

