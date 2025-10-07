from django.db import models
from django.utils.translation import ugettext_lazy as _

class CompetitionRequest(models.Model):

    def request_file_upload_path(instance, filename):
        return '{0}/img/{1}'.format(instance.title, filename)
    title = models.CharField(_("Название заявки"), max_length=256, unique=True)
    user = models.ForeignKey("user.UserModel", verbose_name=_("Создатель работы"), on_delete=models.CASCADE)
    competition = models.ForeignKey("competition.Competition", verbose_name=_("Конкурс"), on_delete=models.CASCADE)
    text = models.TextField(_("Текст заявки"), null=True)
    file = models.FileField(_("Файл заявки"), upload_to=request_file_upload_path, null=True)
    isActive = models.BooleanField(_("Активная"), default=True)
    like = models.PositiveIntegerField(_("Лайки пользователей"), default=0)
    place = models.CharField(_("Места"), max_length=50, null=True)
    trusted = models.BooleanField(_("Одобрен"), default=False)
    date = models.DateField(_("Дата создание"), auto_now=False, auto_now_add=True)


