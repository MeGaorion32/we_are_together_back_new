from django import forms
from django.forms import PasswordInput
from .models import UserModel


class UserModelCreationForm(forms.ModelForm):
    password = forms.CharField(widget=PasswordInput)

    class Meta:
        model = UserModel
        fields = ['email', 'phone', 'password', 'role']

    def save(self, commit=True):
        user = super(UserModelCreationForm, self).save(commit=False)
        user.email = self.cleaned_data["email"]
        user.phone = self.cleaned_data["phone"]
        user.role = self.cleaned_data["role"]
        user.set_password(self.cleaned_data["password"])
        if commit:
            user.save()
        return user


class UserModelChangeForm(forms.ModelForm):
    password = forms.CharField(widget=PasswordInput)

    class Meta:
        model = UserModel
        fields = ['email', 'phone', 'password', 'role',
                  'second_name', 'name', 'last_name']

    def save(self, commit=True):
        user = super(UserModelChangeForm, self).save(commit=False)
        user.email = self.cleaned_data["email"]
        user.phone = self.cleaned_data["phone"]
        user.name = self.cleaned_data["name"]
        user.second_name = self.cleaned_data["second_name"]
        user.last_name = self.cleaned_data["last_name"]
        user.role = self.cleaned_data["role"]
        user.set_password(self.cleaned_data["password"])
        if commit:
            user.save()
        return user
