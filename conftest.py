"""Настройка путей и общие фикстуры для тестов."""

import os
import sys
from datetime import date

import pytest
from django.contrib.auth import get_user_model

# --- 1. Настройка путей (из ПР3) ---
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

# --- 2. Импорты моделей (для ПР15) ---
from plays.models import Play, Show
from bookings.models import Booking

User = get_user_model()


# --- 3. Фикстуры для Django-тестов ---

@pytest.fixture
def user(db):
    """Создает тестового пользователя."""
    return User.objects.create_user(
        username="test_user",
        password="test_password123",
        first_name="Тест",
        phone="+7-900-000-00-00"
    )


@pytest.fixture
def another_user(db):
    """Создает второго пользователя для проверки доступа."""
    return User.objects.create_user(
        username="another_user",
        password="test_password123",
        first_name="Другой",
        phone="+7-900-111-11-11"
    )


@pytest.fixture
def play(db):
    """Создает тестовый спектакль."""
    return Play.objects.create(
        title="Тестовый спектакль",
        genre="Комедия",
        duration_min=120
    )


@pytest.fixture
def show(db, play):
    """Создает тестовый показ."""
    return Show.objects.create(
        play=play,
        datetime="01.12.2026 19:00",
        hall="Тестовый зал",
        rows=10,
        seats_per_row=10
    )


@pytest.fixture
def booking(db, user, show):
    """Создает активное бронирование."""
    return Booking.objects.create(
        user=user,
        show=show,
        row=5,
        seat=5,
        is_cancelled=False
    )
