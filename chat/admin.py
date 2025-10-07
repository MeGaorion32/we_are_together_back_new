from django.contrib import admin
from .models import *


# class MessageInLIne(admin.StackedInline):
#     model = Message
#     list_display = ['room', 'user', 'message']

# @admin.register(Room)
# class RoomAdmin(admin.ModelAdmin):
#     inlines = [MessageInLIne]
#     list_display = ['name']


# @admin.register(Message)
# class MessageInLIne(admin.ModelAdmin):    
#     list_display = ['room', 'user', 'message']

