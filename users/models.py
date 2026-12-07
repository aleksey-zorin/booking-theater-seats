"""Модель пользователя."""

from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    """Кастомная модель пользователя."""

    phone = models.CharField(
        max_length=50,
        blank=True,
        default="",
        verbose_name="Телефон",
    )

    class Meta:
        verbose_name = "Зритель"
        verbose_name_plural = "Зрители"

    def __str__(self) -> str:
        return f"{self.username} ({self.first_name})"
