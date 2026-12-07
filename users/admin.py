"""Админ-панель приложения users."""

from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin

from .models import User


@admin.register(User)
class UserAdmin(BaseUserAdmin):
    """Настройки отображения пользователей в админ-панели."""

    list_display = ("id", "username", "first_name", "email", "phone", "is_staff")
    list_display_links = ("username",)
    search_fields = ("username", "first_name", "email", "phone")
    ordering = ("username",)
    list_per_page = 20

    # Добавляем кастомное поле phone в стандартную форму редактирования
    fieldsets = BaseUserAdmin.fieldsets + (
        ("Дополнительно", {"fields": ("phone",)}),
    )
    add_fieldsets = BaseUserAdmin.add_fieldsets + (
        ("Дополнительно", {"fields": ("phone",)}),
    )
