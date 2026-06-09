import pytest
import requests

from main.api.models.create_user_request import CreateUserRequest
from main.api.models.create_user_responce import CreateUserResponse
from main.api.models.login_user_request import LoginUserRequest

@pytest.mark.api
class TestCreateUser:
    def test_create_user_valid(self):
        login_user_request = LoginUserRequest(username="admin", password="123456")

        login_admin_response = requests.post(
            url="http://localhost:4111/api/auth/token/login",
            json=login_user_request.model_dump(),
            headers={
                "Content-Type": "application/json",
                "accept": "application/json",
            },
        )

        assert login_admin_response.status_code == 200
        token = login_admin_response.json()["token"]



        create_user_request = CreateUserRequest(username="Max224", password="Pas!sw0rd", role="ROLE_USER")
        create_user_response = requests.post(
            url="http://localhost:4111/api/admin/create",
            json=create_user_request.model_dump(),
            headers={
                "Content-Type": "application/json",
                "Authorization": f"Bearer {token}",
            },
        )

        assert response.status_code == 200
        create_user_response = CreateUserResponse(**response.json())
        assert create_user_request.username == create_user_response.user.username
        assert create_user_request.role == create_user_response.user.role

    @pytest.mark.parametrize(
        "username,password",
        [
            ("абв", "Pas!sw0rd"),
            ("ab", "Pas!sw0rd"),
            ("abv!", "Pas!sw0rd"),
            ("max1", "Pas!sw0rд"),
            ("Max2", "Pas!sw0r"),
            ("Max3", "pas!sw0rd"),
            ("Max4", "PASSW!0RD"),
            ("Max5", "PASSW0RD"),
            ("Max6", "PASSWORD"),
        ],
    )
    def test_create_user_invalid(self, username, password):
        login_user_request = LoginUserRequest(username="admin", password="123456")
        login_admin_response = requests.post(
            url="http://localhost:4111/api/auth/token/login",
            json=login_user_request.model_dump(),
            headers={
                "Content-Type": "application/json",
                "accept": "application/json",
            },
        )

        token = login_admin_response.json()["token"]

        create_user_request = CreateUserRequest(username=username, password=password, role="ROLE_USER")

        create_user_response = requests.post(
            url="http://localhost:4111/api/admin/create",
            json=create_user_request.model_dump(),
            headers={
                "Content-Type": "application/json",
                "Authorization": f"Bearer {token}",
            },
        )
        assert create_user_response.status_code == 400