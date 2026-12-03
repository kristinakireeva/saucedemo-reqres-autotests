import allure
import pytest


@allure.epic("REST API ReqRes")
@allure.feature("Регистрация и авторизация (Auth)")
@pytest.mark.api
class TestAuthAPI:

    @allure.title("Успешная регистрация пользователя: {email}")
    @pytest.mark.parametrize(
        "email, password",
        [
            ("eve.holt@reqres.in", "pistol"),
            ("george.bluth@reqres.in", "cityslicka"),
        ],
    )
    def test_register_successful(self, api_client, email, password):
        payload = {"email": email, "password": password}
        response = api_client.post("/register", json=payload)

        with allure.step("Проверка статус-кода 200, наличия ID и токена"):
            assert response.status_code == 200
            body = response.json()
            assert "id" in body
            assert isinstance(body["token"], str) and len(body["token"]) > 0

    @allure.title("Негативный сценарий (внутри теста): регистрация с неполными данными")
    @pytest.mark.parametrize(
        "payload, expected_error",
        [
            ({"email": "sydney@fife"}, "Missing password"),
            ({"password": "pistol"}, "Missing email or username"),
            ({}, "Missing email or username"),
        ],
    )
    def test_register_unsuccessful(self, api_client, payload, expected_error):
        response = api_client.post("/register", json=payload)

        with allure.step("Проверка статус-кода 400 и сообщения об ошибке"):
            assert response.status_code == 400
            assert response.json().get("error") == expected_error

    @allure.title("Успешная авторизация пользователя")
    def test_login_successful(self, api_client):
        payload = {"email": "eve.holt@reqres.in", "password": "cityslicka"}
        response = api_client.post("/login", json=payload)

        with allure.step("Проверка статус-кода 200 и получения токена"):
            assert response.status_code == 200
            assert "token" in response.json()

    @allure.title("Негативный сценарий (внутри теста): авторизация без пароля или email")
    @pytest.mark.parametrize(
        "payload, expected_error",
        [
            ({"email": "peter@klaven"}, "Missing password"),
            ({"password": "cityslicka"}, "Missing email or username"),
        ],
    )
    def test_login_unsuccessful(self, api_client, payload, expected_error):
        response = api_client.post("/login", json=payload)

        with allure.step("Проверка статус-кода 400 и текста ошибки"):
            assert response.status_code == 400
            assert response.json().get("error") == expected_error
