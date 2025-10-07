from django.db import models
from django.utils.translation import ugettext_lazy as _


class Info(models.Model):

    staff = models.ManyToManyField("Staff", verbose_name=_("Коллектив"))
    palace = models.TextField(_("О дворце"))
    university = models.TextField(_("Педагогический университет"))
    phone = models.CharField(_("Номер телефона"), max_length=256)
    adress = models.ManyToManyField("Address", verbose_name=_("Адреса"))


class Staff(models.Model):

    def img_upload_path(instance, filename):
        return '{0}/img/{1}'.format(instance.fio, filename)

    fio = models.CharField(_("Фамилия, имя, отчество"), max_length=256)
    email = models.EmailField(_("E-mail сотрудника"), max_length=256)
    image = models.ImageField(_("Фото сотрудника"), upload_to=img_upload_path)
    phone = models.CharField(_("Телефон сотрудника"), max_length=50)
    description = models.TextField(_("Описание сотрудника"))

    def __str__(self):
        return self.fio



class Address(models.Model):

    address = models.CharField(_("Адреса"), max_length=256)

    def __str__(self):
        return self.adress





    

  
