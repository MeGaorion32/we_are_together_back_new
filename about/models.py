from django.db import models
from django.utils.translation import ugettext_lazy as _


class About(models.Model):
    content = models.TextField(_("Контент страницы"))

    class Meta:
        verbose_name = "О нас"
        verbose_name_plural = "О нас"



