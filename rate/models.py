from django.db import models
from django.utils.translation import ugettext_lazy as _


class Rate(models.Model):

    work = models.ForeignKey("competitionrequests.CompetitionRequest", verbose_name=_("Работа"), on_delete=models.CASCADE, null=True)
    user = models.ForeignKey("user.UserModel", verbose_name=_("Пользователь"), on_delete=models.CASCADE)
    rate = models.FloatField(_("Оценка"))
    isJury = models.BooleanField(_("Оценка жюри"), default=False)

    class Meta:
        verbose_name = "Рейтинг"
        verbose_name_plural = "Рейтинги"
