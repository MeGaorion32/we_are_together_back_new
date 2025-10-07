from django.contrib import admin
from document.models import Document

# admin.site.register(Document)


@admin.register(Document)
class DocumentList(admin.ModelAdmin):
    list_display = ['id', 'competition', 'name', 'created']
    search_fields = ('id', 'competition__name', 'name', 'created')

