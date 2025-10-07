from django.db import models
from django.utils.translation import ugettext_lazy as _
from django.conf import settings

class News(models.Model):

    def file_upload_path(instance, filename):
        return '{0}/img/{1}'.format(instance.title, filename)

    title = models.CharField(_("Называние новости"), max_length=256)
    text = models.TextField(_("Текст новости"))
    file = models.FileField(_("Файл для новости"), upload_to=file_upload_path)
    publication_date = models.DateField(_("Дата публикации"), auto_now_add=True)

    class Meta:
        verbose_name = "Новость"
        verbose_name_plural = "Новости"

    def __str__(self):
        return self.title

    def img(self):
        """Возвращает изображение с полным юрл"""
        if self.file:
            return settings.BASE_URL + self.file.url
        return ''

# Create your models here.
