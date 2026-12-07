"""Формы приложения users."""

from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import User


class RegisterForm(UserCreationForm):
    """Форма регистрации нового пользователя."""

    class Meta(UserCreationForm.Meta):
        model = User
        fields = ("username", "first_name", "email", "phone")


class ProfileForm(forms.ModelForm):
    """Форма редактирования профиля."""

    class Meta:
        model = User
        fields = ("first_name", "email", "phone")
        # username (логин) сюда НЕ включен, менять его нельзя
