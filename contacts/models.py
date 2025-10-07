from django.db import models
from django.utils.translation import ugettext_lazy as _


class Contacts(models.Model):
    content = models.TextField(_("Контент страницы"))

    class Meta:
        verbose_name = "Контакты"
        verbose_name_plural = "Контакты"



