from django.db import models
from user.models import UserModel
from django.utils.translation import ugettext_lazy as _


class Room(models.Model):

    name = models.CharField(verbose_name="Называние группы", max_length=50)

    class Meta:
        verbose_name = "Группа"
        verbose_name_plural = "Группы"


class Message(models.Model):

    room = models.ForeignKey("Room", verbose_name=_(
        "Какой групп"), on_delete=models.CASCADE)
    user = models.ForeignKey(UserModel, verbose_name=_(
        "Отправитель"), on_delete=models.CASCADE)
    message = models.TextField(verbose_name="Сообщение")
    sended_at = models.DateTimeField(
        verbose_name="Время сообщении", auto_now_add=True)

    class Meta:
        verbose_name = "Сообщение"
        verbose_name_plural = "Сообщении"
