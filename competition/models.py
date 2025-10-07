from django.db import models
from django.db.models.fields import DateTimeField
from django.utils.translation import ugettext_lazy as _
from django.conf import settings
from functools import reduce
from django.db.models.signals import post_save, pre_save, pre_delete
from django.dispatch import receiver
from PIL import Image


class Competition(models.Model):
    """Конкурс"""
    name = models.CharField(_("Название конкурса"), max_length=256)
    description = models.TextField(_("Описание конкурса"))
    on_duty = models.ForeignKey("user.UserModel", verbose_name=_(
        "Ответственный за конкурс"), on_delete=models.SET_NULL, null=True, blank=True)

    def competition_preview_img_upload_path(instance, filename):
        ext = '.' + filename.split('.')[-1]
        return 'competitions/{0}/preview{1}'.format(instance.id, ext)
    preview_img = models.FileField(
        _("Превью"), upload_to=competition_preview_img_upload_path)
    creation_date = models.DateTimeField(
        _("Время создания"), auto_now_add=True)
    open = models.BooleanField(_("Открыт/Закрыт"), default=False)
    round = models.PositiveSmallIntegerField(_("Раунд конкурса"), default=0)
    template = models.JSONField(_("Шаблон"))
    registration = models.BooleanField(
        _("Открытие регистрации"), default=False)

    class Meta:
        verbose_name = "Конкурс"
        verbose_name_plural = "Конкурсы"

    def __str__(self):
        return self.name

    def img(self):
        """Возвращает изображение с полным юрл"""
        if self.preview_img:
            return settings.BASE_URL + self.preview_img.url
        return ''

    def date(self):
        """Возвращает отформатированную дату"""
        if self.creation_date:
            return self.creation_date.strftime("%d.%m.%Y %H:%M:%S")
        return ''

    def nominations(self):
        """Возвращает список номинаций конкурса"""
        if self.id:
            return Nomination.objects.filter(competition=self.id)
        return []

    def criterions(self):
        """Возвращает список критериев конкурса"""
        if self.id:
            return Criterion.objects.filter(competition=self.id)
        return []


@receiver(pre_save, sender=Competition)
def delete_old_competition_preview_image(sender, instance=None, **kwargs):
    """Удаляет старое фото, если загружается новое"""
    if instance.preview_img:
        try:
            old_img = Competition.objects.get(pk=instance.pk).preview_img
        except Competition.DoesNotExist:
            return
        else:
            new_img = instance.preview_img

            if old_img != new_img:
                old_img.delete(save=False)


class Nomination(models.Model):
    """Номинация"""
    competition = models.ForeignKey(
        "Competition", verbose_name=_("Конкурс"), on_delete=models.CASCADE)
    name = models.CharField(_("Название номинации"), max_length=256)
    ageCategory = models.CharField(_("Возрастная категория"), max_length=256)
    description = models.TextField(_("Описание номинации"))
    jury = models.ManyToManyField(
        "user.UserModel", verbose_name=_("Жюри номинации"))

    class Meta:
        verbose_name = "Номинация"
        verbose_name_plural = "Номинации"
    
    def __str__(self):
        return self.name

    def works(self):
        """Возвращает список проверенных ответсвенным работ по номинации"""
        if self.id:
            return Work.objects.filter(nomination=self.id, round=self.competition.round, trusted=True, rejected=False)
        return []

    def all_works(self):
        """Возвращает список всех работ по номинации"""
        if self.id:
            return Work.objects.filter(nomination=self.id, round=self.competition.round)
        return []


class Criterion(models.Model):
    """Критерий"""
    competition = models.ForeignKey(
        "Competition", verbose_name=_("Конкурс"), on_delete=models.CASCADE)
    name = models.CharField(_("Название критерия"), max_length=256)
    max_score = models.PositiveSmallIntegerField(_("Максимальный балл"))

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "Критерия"
        verbose_name_plural = "Критерии"

class Work(models.Model):
    """Работа"""
    nomination = models.ForeignKey(
        "Nomination", verbose_name=_("Номинация"), on_delete=models.CASCADE)
    name = models.CharField(_("Название работы"), max_length=256)
    user = models.ForeignKey("user.UserModel", verbose_name=_(
        "Автор"), on_delete=models.CASCADE)
    member_name = models.CharField(_("Имя"), max_length=50, blank=True, null=True)
    member_phone = models.CharField(_("Телефон"), max_length=50, blank=True, null=True)
    member_class = models.PositiveSmallIntegerField(_("Класс"), blank=True, null=True)
    member_age = models.CharField(_("Возраст"), max_length=50, blank=True, null=True)
    member_education_organization_name = models.CharField(
        _("Наименование образовательной организации"), max_length=256)
    member_city = models.CharField(_("Город"), max_length=100)
    member_region = models.CharField(_("Регион"), max_length=100)
    member_head_fio = models.CharField(
        _("ФИО руководителя учащегося"), max_length=256)
    member_head_post = models.CharField(
        _("Должность руководителя учащегося"), max_length=256)

    def work_preview_img_upload_path(instance, filename):
        ext = '.' + filename.split('.')[-1]
        return 'works/{0}/preview{1}'.format(instance.id, ext)
    preview_img = models.ImageField(
        _("Превью"), upload_to=work_preview_img_upload_path, null=True)
    round = models.PositiveSmallIntegerField(_("Раунд"))
    rejected = models.BooleanField(_("Отказ"), default=False)
    reject_reason = models.TextField(
        _("Причина отказа"), blank=True, null=True)
    trusted = models.BooleanField(_("Принятие"), default=False)
    creation_date = models.DateTimeField(
        _("Время создания"), auto_now_add=True)

    class Meta:
        verbose_name = "Работа"
        verbose_name_plural = "Работы"

    def __str__(self):
        return self.name

    def img(self):
        """Возвращает полный юрл превью"""
        if self.preview_img:
            return settings.BASE_URL + self.preview_img.url
        return ''

    def date(self):
        """Возвращает отформатированную дату"""
        if self.creation_date:
            return self.creation_date.strftime("%d.%m.%Y %H:%M:%S")
        return ''

    def imgs(self):
        """Возвращает список изображений работы"""
        if self.id:
            return WorkImg.objects.filter(work=self.id)
        return []

    def videos(self):
        """Возвращает список видео работы"""
        if self.id:
            return WorkVideo.objects.filter(work=self.id)
        return []

    def texts(self):
        """Возвращает список описаний работы"""
        if self.id:
            return WorkText.objects.filter(work=self.id)
        return []

    def docs(self):
        """Возвращает список доп файлов работы"""
        if self.id:
            return WorkDoc.objects.filter(work=self.id)
        return []

    def otherusers(self):
        """Возвращает список других участников работы"""
        if self.id:
            return WorkOtherUser.objects.filter(work=self.id)
        return []


    def user_ratings(self):
        """Возвращает список оценок пользователей"""
        if self.id:
            return WorkRate.objects.filter(work=self.id, criterion=None)
        return []

    def jury_ratings(self):
        """Возвращает список оценок жюри"""
        if self.id:
            return WorkRate.objects.filter(work=self.id, user__role='Jury')
        return []

    def user_rating(self):
        """Возвращает среднюю алгебраическую оценок пользователей"""
        if self.id:
            rates = WorkRate.objects.filter(work=self.id, criterion=None)
            if len(rates) > 0:
                rates_scores_only = list(map(lambda x: x.score, rates))
                medium_score = reduce(
                    lambda x, y: x+y, rates_scores_only) / len(rates_scores_only)
                return round(medium_score, 2)
        return 0

    def jury_rating(self):
        """Возвращает среднюю алгебраическую оценок жюри"""
        if self.id:
            rates = WorkRate.objects.filter(work=self.id, user__role='Jury')
            if len(rates) > 0:
                rates_scores_only = list(map(lambda x: x.score, rates))
                medium_score = reduce(
                    lambda x, y: x+y, rates_scores_only) / len(rates_scores_only)
                return round(medium_score, 2)
        return 0


@receiver(pre_save, sender=Work)
def delete_old_work_preview_image(sender, instance=None, **kwargs):
    """Удаляет старое фото, если загружается новое"""
    if instance.preview_img:
        try:
            old_img = Work.objects.get(pk=instance.pk).preview_img
        except Work.DoesNotExist:
            return
        else:
            new_img = instance.preview_img

            if old_img != new_img:
                old_img.delete(save=False)


# @receiver(pre_save, sender=Work)
# def resize_img(sender, instance=None, **kwargs):
#     if instance.preview_img:
#         preview_img = instance.preview_img
#         path = instance.img
#         _MAX_SIZE = 300
#         width = preview_img.width
#         height = preview_img.height

#         max_size = max(width, height)
#         if max_size > _MAX_SIZE:            
#             image = Image.open(preview_img.file.file)
#             print(preview_img.url)
#             image = image.resize(
#                 (round(width / max_size * _MAX_SIZE),
#                  round(height / max_size * _MAX_SIZE)),
#                 Image.ANTIALIAS
#             )
#             width = image.width
#             height = image.height
#             leftcrop = (max(width, height) / 2) - (min(width, height) / 2)
#             topcrop = 0
#             rightcrop = (max(width, height) / 2) + (min(width, height) / 2)
#             bottomcrop = min(width, height)
#             image = image.crop((leftcrop, topcrop, rightcrop, bottomcrop))

#             image.save(preview_img.path)


class WorkImg(models.Model):
    """Изображение работы"""
    work = models.ForeignKey("Work", verbose_name=_(
        "Работа"), on_delete=models.CASCADE)

    def work_img_upload_path(instance, filename):
        ext = '.' + filename.split('.')[-1]
        return 'works/{0}/imgs/{1}/img{2}'.format(instance.work.id, instance.id, ext)
    img = models.ImageField(_("Изображение"), upload_to=work_img_upload_path)

    class Meta:
        verbose_name = "Картинка для работ"
        verbose_name_plural = "Картинки для работ"
    

    def get_img(self):
        """Возвращает полный юрл до изображения"""
        if self.img:
            return settings.BASE_URL + self.img.url
        return ''


@receiver(pre_save, sender=WorkImg)
def delete_old_work_image(sender, instance=None, **kwargs):
    """Удаляет старое фото, если загружается новое"""
    if instance.img:
        try:
            old_img = WorkImg.objects.get(pk=instance.pk).img
        except WorkImg.DoesNotExist:
            return
        else:
            new_img = instance.img

            if old_img != new_img:
                old_img.delete(save=False)


# @receiver(pre_save, sender=WorkImg)
# def resize_img(sender, instance=None, **kwargs):
#     if instance.img:
#         img = instance.img
#         _MAX_SIZE = 600
#         width = img.width
#         height = img.height

#         max_size = max(width, height)
#         if max_size > _MAX_SIZE:            
#             image = Image.open(img.path)
#             image = image.resize(
#                 (round(width / max_size * _MAX_SIZE),
#                  round(height / max_size * _MAX_SIZE)),
#                 Image.ANTIALIAS
#             )
#             width = image.width
#             height = image.height
#             leftcrop = (max(width, height) / 2) - (min(width, height) / 2)
#             topcrop = 0
#             rightcrop = (max(width, height) / 2) + (min(width, height) / 2)
#             bottomcrop = min(width, height)
#             image = image.crop((leftcrop, topcrop, rightcrop, bottomcrop))

#             image.save(img.path)


class WorkDoc(models.Model):
    """Доп файлы работы"""
    work = models.ForeignKey("Work", verbose_name=_(
        "Работа"), on_delete=models.CASCADE)

    def work_doc_upload_path(instance, filename):
        ext = '.' + filename.split('.')[-1]
        return 'works/{0}/docs/doc{1}{2}'.format(instance.work.id, instance.id, ext)
    doc = models.FileField(_("Документ"), upload_to=work_doc_upload_path)

    def get_doc(self):
        if self.doc:
            return settings.BASE_URL + self.doc.url
        return ''

    class Meta:
        verbose_name = "Документ для работ"
        verbose_name_plural = "Документы для работ"


@receiver(pre_save, sender=WorkDoc)
def delete_old_work_image(sender, instance=None, **kwargs):
    """Удаляет старый файл, если загружается новый"""
    if instance.doc:
        try:
            old_doc = WorkDoc.objects.get(pk=instance.pk).doc
        except WorkDoc.DoesNotExist:
            return
        else:
            new_doc = instance.doc

            if old_doc != new_doc:
                old_doc.delete(save=False)


class WorkVideo(models.Model):
    """Видео работы"""
    work = models.ForeignKey("Work", verbose_name=_(
        "Работа"), on_delete=models.CASCADE)
    video = models.URLField(_("Ссылка на YouTube"), max_length=500)

    class Meta:
        verbose_name = "Видео для работ"
        verbose_name_plural = "Видео для работ"


class WorkText(models.Model):
    """Описание работы"""
    work = models.ForeignKey("Work", verbose_name=_(
        "Работа"), on_delete=models.CASCADE)
    text = models.TextField(_("Текст"))

    class Meta:
        verbose_name = "Текст для работ"
        verbose_name_plural = "Тексты для работ"

class WorkOtherUser(models.Model):
    """Другие участники работы"""
    work = models.ForeignKey("Work", verbose_name=_(
        "Работа"), on_delete=models.CASCADE)
    otheruser = models.CharField(_("Другой участник"), max_length=500, blank=True, null=True)

    class Meta:
        verbose_name = "Другие участники работ"
        verbose_name_plural = "Другие участники работ"


class WorkRate(models.Model):
    """Оценка работы"""
    work = models.ForeignKey("Work", verbose_name=_(
        "Работа"), on_delete=models.CASCADE)
    criterion = models.ForeignKey("Criterion", verbose_name=_(
        "Критерий"), on_delete=models.CASCADE, null=True)
    user = models.ForeignKey("user.UserModel", verbose_name=_(
        "Пользователь"), on_delete=models.CASCADE, blank=True, null=True)
    # score = models.PositiveSmallIntegerField(_("Баллы"))
    score = models.FloatField(_("Баллы"))

    class Meta:
        verbose_name = "Рейтинг для работ"
        verbose_name_plural = "Рейтинги для работ"

    
