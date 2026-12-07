"""Представления для работы с пользователями."""

from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from django.views.generic import CreateView, UpdateView
from django.shortcuts import render

from .forms import RegisterForm, ProfileForm
from .models import User


class RegisterView(CreateView):
    """Страница регистрации."""
    form_class = RegisterForm
    template_name = "users/register.html"
    success_url = reverse_lazy("users:register_done")


def register_done(request):
    """Страница успешной регистрации."""
    return render(request, "users/register_done.html")


class ProfileUpdateView(LoginRequiredMixin, UpdateView):
    """Редактирование профиля (только для авторизованных)."""
    model = User
    form_class = ProfileForm
    template_name = "users/profile.html"
    success_url = reverse_lazy("users:profile")

    def get_object(self, queryset=None):
        # Всегда возвращаем текущего пользователя.
        # Так пользователь не сможет открыть /users/profile/5/ и изменить чужой профиль
        return self.request.user
