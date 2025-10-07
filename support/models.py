from django.db import models
from django.utils.translation import ugettext_lazy as _

class SupportMsg(models.Model):
    user = models.ForeignKey("user.UserModel", verbose_name=_("Пользователь"), on_delete=models.CASCADE, null=True, blank=True)
    text = models.TextField(_("Текст"), default="text")
    email = models.EmailField(_("email"), max_length=254, default="mail@mail.ru")
    name = models.CharField(_("Имя"), max_length=50, default="name")
