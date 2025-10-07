
from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from .forms import UserModelCreationForm, UserModelChangeForm
from .models import UserModel


class UserModelAdmin(admin.ModelAdmin):
    add_form = UserModelCreationForm
    form = UserModelChangeForm
    model = UserModel
    list_display = ['id', 'name', 'second_name', 'last_name', 'email', 'phone']
    search_fields = ('id', 'name', 'second_name', 'last_name', 'phone', 'email', 'role')


admin.site.register(UserModel, UserModelAdmin)
