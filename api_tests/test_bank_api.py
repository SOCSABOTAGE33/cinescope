import pytest
import requests

# Базовые настройки
BASE_URL = "http://localhost:4111/api"
AUTH_URL = f"{BASE_URL}/auth/token/login"

# Исправленные креды админа из твоего Сваггера
ADMIN_REG = {
    "username": "admin",
    "password": "123456"  # Поменяли на правильный пароль со скрина
}


def test_get_admin_token():
    # Используем json= вместо data=, чтобы requests сам выставил Content-Type: application/json
    response = requests.post(url=AUTH_URL, json=ADMIN_REG)

    # Теперь проверяем статус-код
    assert response.status_code == 200, f"Провалили авторизацию! Код: {response.status_code}, Ответ: {response.text}"

    # Вытаскиваем токен
    response_body = response.json()
    token = response_body.get("token")

    assert token is not None, "Поле 'token' отсутствует в ответе бэкенда!"

    print(f"\n[УСПЕХ] Токен получен: {token[:20]}...")  # Выведем кусочек токена в консоль