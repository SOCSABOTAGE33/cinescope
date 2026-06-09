import pytest
import requests


# Переименовали в TestCreateAccount, чтобы pytest точно его зарейзил
class TestCreateAccount:

    def test_create_account(self):
        # 1. Логин под админом
        login_admin_response = requests.post(
            url="http://localhost:4111/api/auth/token/login",
            json={"username": "admin", "password": "123456"},
            headers={
                "Content-Type": "application/json",
                "accept": "application/json",
            },
        )
        assert login_admin_response.status_code == 200
        admin_token = login_admin_response.json().get("token")

        # 2. Создание пользователя Max204
        create_user_response = requests.post(
            url="http://localhost:4111/api/admin/create",
            json={
                "username": "Max207",
                "password": "Pas!sw0rd",
                "role": "ROLE_USER",
            },
            headers={
                "Content-Type": "application/json",
                "Authorization": f"Bearer {admin_token}",
            },
        )
        assert create_user_response.status_code == 200

        # 3. Логин под созданным пользователем Max204
        login_user_response = requests.post(
            url="http://localhost:4111/api/auth/token/login",
            json={"username": "Max207", "password": "Pas!sw0rd"},
            headers={
                "Content-Type": "application/json",
                "accept": "application/json",
            },
        )
        assert login_user_response.status_code == 200
        user_token = login_user_response.json().get("token")

        # 4. Создание аккаунта для нового пользователя
        create_account_response = requests.post(
            url="http://localhost:4111/api/account/create",
            headers={
                "accept": "application/json",
                "Authorization": f"Bearer {user_token}",  # Запятая добавлена
            },
        )

        assert create_account_response.status_code == 201
        assert create_account_response.json().get("balance") == 0