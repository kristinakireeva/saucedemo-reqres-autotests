import allure
import pytest
from api.models import (
    CreateUserResponse,
    SingleUserResponse,
    UpdateUserResponse,
    UserListResponse,
)


@allure.epic("REST API ReqRes")
@allure.feature("Управление пользователями (Users CRUD)")
@pytest.mark.api
class TestUsersAPI:

    @allure.title("Получение списка пользователей на странице {page_num}")
    @pytest.mark.parametrize("page_num", [1, 2])
    def test_get_users_list(self, api_client, page_num):
        response = api_client.get("/users", params={"page": page_num})

        with allure.step("Проверка статус-кода 200 и структуры ответа"):
            assert response.status_code == 200
            parsed_data = UserListResponse(**response.json())
            assert parsed_data.page == page_num
            assert len(parsed_data.data) > 0

    @allure.title("Получение данных существующего пользователя с ID={user_id}")
    @pytest.mark.parametrize("user_id", [1, 2, 3, 4])
    def test_get_single_user_positive(self, api_client, user_id):
        response = api_client.get(f"/users/{user_id}")

        with allure.step("Проверка статус-кода 200 и валидация данных пользователя"):
            assert response.status_code == 200
            parsed_data = SingleUserResponse(**response.json())
            assert parsed_data.data.id == user_id
            assert "@" in parsed_data.data.email

    @allure.title("Негативный сценарий (через фикстуру): повторная проверка несуществующего пользователя")
    def test_get_non_existent_user_with_fixture(self, api_client, missing_user_id):
        with allure.step(f"Повторный запрос несуществующего ID={missing_user_id}"):
            response = api_client.get(f"/users/{missing_user_id}")
            assert response.status_code == 404
            assert response.json() == {}

    @allure.title("Создание нового пользователя: {name} ({job})")
    @pytest.mark.parametrize(
        "name, job",
        [
            ("Kristina", "QA Automation Engineer"),
            ("Alex", "Python Developer"),
            ("Elena", "Project Manager"),
        ],
    )
    def test_create_user(self, api_client, name, job):
        payload = {"name": name, "job": job}
        response = api_client.post("/users", json=payload)

        with allure.step("Проверка статус-кода 201 и полей созданного пользователя"):
            assert response.status_code == 201
            parsed_data = CreateUserResponse(**response.json())
            assert parsed_data.name == name
            assert parsed_data.job == job
            assert parsed_data.id.isdigit()

    @allure.title("Полное обновление пользователя (PUT) с ID={user_id}")
    @pytest.mark.parametrize("user_id", [2, 3])
    def test_update_user_put(self, api_client, user_id):
        payload = {"name": "Updated Name", "job": "Senior QA"}
        response = api_client.put(f"/users/{user_id}", json=payload)

        with allure.step("Проверка статус-кода 200 и обновленных данных"):
            assert response.status_code == 200
            parsed_data = UpdateUserResponse(**response.json())
            assert parsed_data.name == payload["name"]
            assert parsed_data.job == payload["job"]

    @allure.title("Частичное обновление пользователя (PATCH) с ID={user_id}")
    @pytest.mark.parametrize("user_id", [2, 3, 4])
    def test_update_user_patch(self, api_client, user_id):
        payload = {"job": "Lead Automation Engineer"}
        response = api_client.patch(f"/users/{user_id}", json=payload)

        with allure.step("Проверка статус-кода 200 и обновленной должности"):
            assert response.status_code == 200
            assert response.json()["job"] == payload["job"]
            assert "updatedAt" in response.json()

    @allure.title("Удаление пользователя с ID={user_id}")
    @pytest.mark.parametrize("user_id", [2, 3, 4])
    def test_delete_user(self, api_client, user_id):
        response = api_client.delete(f"/users/{user_id}")

        with allure.step("Проверка статус-кода 204 и пустого тела ответа"):
            assert response.status_code == 204
            assert response.text == ""
