"""Админ-панель приложения users."""

from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin

from bookings.models import Booking
from .models import User


class BookingInline(admin.TabularInline):
    """Отображение броней пользователя прямо в его карточке."""
    model = Booking
    extra = 0
    fields = ("show", "row", "seat", "is_cancelled")
    readonly_fields = ("show", "row", "seat")
    can_delete = False

    def has_add_permission(self, request, obj=None):
        return False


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

    # Подключаем связанные брони
    inlines = (BookingInline,)
