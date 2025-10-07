from django.db import models
from django.utils.translation import ugettext_lazy as _
from django.conf import settings


class Document(models.Model):

    def document_upload_path(instance, filename):
        return '{0}/document/{1}'.format(instance.id, filename)

    user = models.ManyToManyField("user.UserModel", related_name="user_document", verbose_name=_("Пользователь"))
    competition = models.ForeignKey("competition.Competition", verbose_name=_("Конкурс документа"), on_delete=models.CASCADE, blank=True, null=True)
    name = models.CharField(_("Названия документа"), max_length=256)
    file = models.FileField(_("Файл документа"), upload_to=document_upload_path)
    created = models.DateTimeField(_("Время создания"), auto_now_add=True)

    class Meta:
        verbose_name = "Документ"
        verbose_name_plural = "Документы"

    def __str__(self):
        return self.name

    def document(self):
        """Возвращает документ с полным юрл"""
        if self.file:
            return settings.BASE_URL + self.file.url
        return ''




