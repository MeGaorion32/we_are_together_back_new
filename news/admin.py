from django.contrib import admin
from news.models import News


@admin.register(News)
class NewsList(admin.ModelAdmin):
    list_display = ['id', 'title', 'text','publication_date']
    search_fields = ('id', 'title', 'text','publication_date')
