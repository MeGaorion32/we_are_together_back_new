from django.db import models
from django.utils.translation import ugettext_lazy as _


class Comments(models.Model):
    text = models.TextField(_("Коментария"))
    user = models.ForeignKey("user.UserModel", verbose_name=_("Пользователь"), on_delete=models.CASCADE, blank=True, null=True)
    news = models.ForeignKey("news.News", verbose_name=_("Новость"), null=True, blank=True, on_delete=models.CASCADE)
    work = models.ForeignKey("competition.Work", null=True, blank=True, verbose_name=_("Работа"), on_delete=models.CASCADE)
    date = models.DateField(_("Дата"), auto_now_add=True)    
    comment = models.ForeignKey("self", verbose_name=_("Комментарий, на который отвечает данный комментарий"),  blank=True, null=True, on_delete=models.CASCADE)
    trusted = models.BooleanField(_("Одобрен"), default=False)

    class Meta:
        verbose_name = "Комментария"
        verbose_name_plural = "Комментарии"

    def __str__(self):
        return self.text