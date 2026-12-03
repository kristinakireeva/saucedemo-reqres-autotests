import os
import allure
import pytest
from playwright.sync_api import sync_playwright
from api.client import ReqResClient


@pytest.fixture(scope="session")
def api_client():
    """Фикстура инициализации API-клиента ReqRes."""
    return ReqResClient()


@pytest.fixture
def missing_user_id(api_client):
    """
    Негативный сценарий внутри фикстуры:
    проверяем, что запрос несуществующего пользователя возвращает 404 и пустой JSON.
    """
    non_existent_id = 999
    with allure.step(f"Фикстура: проверка отсутствия пользователя с ID={non_existent_id} (ожидаем 404)"):
        response = api_client.get(f"/users/{non_existent_id}")
        assert response.status_code == 404, f"Ожидался статус 404, но получен {response.status_code}"
        assert response.json() == {}, "Ожидалось пустое тело ответа для несуществующего пользователя"
    return non_existent_id


@pytest.fixture(scope="function")
def page(request):
    """
    Фикстура запуска браузера Chromium.
    Локально открывает окно браузера с замедлением slow_mo=500 мс, чтобы были видны все действия.
    В CI/CD и Docker (при CI=true) переключается в фоновый режим headless=True.
    При падении UI-теста прикрепляет в Allure скриншот, HTML страницы и логи консоли браузера.
    """
    is_ci = os.getenv("CI", "false").lower() == "true"
    console_logs = []

    with sync_playwright() as p:
        browser = p.chromium.launch(
            headless=is_ci,
            slow_mo=0 if is_ci else 500,
        )
        context = browser.new_context(viewport={"width": 1280, "height": 800})
        page = context.new_page()

        page.on("console", lambda msg: console_logs.append(f"[{msg.type}] {msg.text}"))
        page.on("pageerror", lambda err: console_logs.append(f"[PAGEERROR] {err}"))

        yield page

        if hasattr(request.node, "rep_call") and request.node.rep_call.failed:
            allure.attach(
                page.screenshot(full_page=True),
                name="Screenshot on failure",
                attachment_type=allure.attachment_type.PNG,
            )
            allure.attach(
                page.content(),
                name="Page HTML source",
                attachment_type=allure.attachment_type.HTML,
            )
            if console_logs:
                allure.attach(
                    "\n".join(console_logs),
                    name="Browser Console Logs",
                    attachment_type=allure.attachment_type.TEXT,
                )

        context.close()
        browser.close()


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Хук для отслеживания статуса выполнения теста (нужен для снятия скриншота при падении)."""
    outcome = yield
    rep = outcome.get_result()
    setattr(item, f"rep_{rep.when}", rep)
