from django.db import models
from django.utils.translation import ugettext_lazy as _


class Novgorod(models.Model):
    content = models.TextField(_("Контент страницы"))

    class Meta:
        verbose_name = "Новгород"
        verbose_name_plural = "Новгород"



