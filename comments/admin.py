from django.contrib import admin
from comments.models import Comments

@admin.register(Comments)
class CommentsList(admin.ModelAdmin):
    list_display = ['id', 'text', 'user', 'news', 'work', 'comment', 'trusted']
    search_fields = ('id', 'text', 'user__email', 'news__title', 'work__name', 'comment__text')


