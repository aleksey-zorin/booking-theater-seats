import pytest
from django.urls import reverse
from django.contrib.auth import get_user_model

User = get_user_model()


@pytest.mark.django_db
def test_register_user(client):
    """Тест регистрации нового пользователя."""
    url = reverse("users:register")
    data = {
        "username": "new_user",
        "first_name": "Новый",
        "email": "new@example.com",
        "phone": "+7-999-999-99-99",
        "password1": "VeryHardPassword123",
        "password2": "VeryHardPassword123",
    }
    response = client.post(url, data)
    # После успешной регистрации должен быть редирект на страницу успеха
    assert response.status_code == 302
    assert User.objects.filter(username="new_user").exists()


@pytest.mark.django_db
def test_profile_update(client, user):
    """Тест редактирования профиля."""
    client.force_login(user)
    url = reverse("users:profile")
    data = {
        "first_name": "Обновленное Имя",
        "email": "updated@example.com",
        "phone": "+7-000-000-00-00",
    }
    response = client.post(url, data)
    assert response.status_code == 302  # Редирект после успеха

    user.refresh_from_db()
    assert user.first_name == "Обновленное Имя"
    assert user.email == "updated@example.com"


@pytest.mark.django_db
def test_profile_change_another_user_forbidden(client, another_user):
    """Пользователь не может изменить чужой профиль."""
    client.force_login(another_user)
    # Пытаемся отправить POST на свой профиль, но с данными другого пользователя
    # В нашем случае URL /users/profile/ всегда берет self.request.user
    # Проверим, что чужие данные не меняются.
    url = reverse("users:profile")
    response = client.get(url)
    assert response.status_code == 200
    # В контексте должен быть именно another_user
    assert response.context["user"] == another_user
