from django.contrib import admin
from rate.models import Rate


# admin.site.register(Rate)


@admin.register(Rate)
class RateList(admin.ModelAdmin):
    list_display = ['work', 'user', 'rate', 'isJury']