from django.contrib.auth.models import AbstractUser, UserManager
from django.db import models
from django.utils.translation import ugettext_lazy as _
from django.conf import settings
from django.db.models.signals import post_save
from django.dispatch import receiver
from rest_framework.authtoken.models import Token


class CustomUserManager(UserManager):
    def create_superuser(self, email, password, **extra_fields):
        extra_fields.setdefault('is_staff', True)
        extra_fields.setdefault('is_superuser', True)
        extra_fields.setdefault('is_active', True)
        extra_fields.setdefault('role', 'Admin')

        if extra_fields.get('is_staff') is not True:
            raise ValueError('Superuser must have is_staff=True.')
        if extra_fields.get('is_superuser') is not True:
            raise ValueError('Superuser must have is_superuser=True.')

        return self._create_user(email, password, **extra_fields)

    def _create_user(self, email, password, **extra_fields):
        if not email:
            raise ValueError('The Email must be set')
        email = self.normalize_email(email)
        user = self.model(email=email, **extra_fields)
        user.set_password(password)
        user.save(using=self._db)
        return user


class UserModel(AbstractUser):
    phone = models.CharField(_("Номер телефона"), max_length=50, blank=True, null=True)    
    username = None
    ROLES = (
        ('User', 'Пользователь'),
        ('Admin', 'Админ'),
        ('Jury', 'Жюри'),
        ('Moderator', 'Модератор'),
        ('OnDuty', 'Ответственный'),
    )
    second_name = models.CharField(
        _("Фамилия"), max_length=100, null=True, blank=True)
    name = models.CharField(_("Имя"), max_length=100, null=True, blank=True)
    last_name = models.CharField(
        _("Отчество"), max_length=100, null=True, blank=True)

    email = models.EmailField(_("Email"), max_length=254, unique=True)
    role = models.CharField(_("Роль"), choices=ROLES,
                            max_length=20, default='User')
    
    REQUIRED_FIELDS = []  # Убрали все обязательные поля кроме email
    USERNAME_FIELD = 'email'

    objects = CustomUserManager()  # Используем кастомный менеджер

    class Meta:
        verbose_name = "Пользователь"
        verbose_name_plural = "Пользователи"

    def __str__(self):
        return self.email


@receiver(post_save, sender=settings.AUTH_USER_MODEL)
def account_post_save(sender, instance=None, created=False, **kwargs):
    if created:
        Token.objects.create(user=instance)