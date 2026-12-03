import allure
from playwright.sync_api import Page


class BasePage:
    def __init__(self, page: Page):
        self.page = page
        self.base_url = "https://saucedemo.com"

    def open(self, path: str = "/"):
        url = f"{self.base_url}{path}"
        with allure.step(f"Открыть страницу {url}"):
            self.page.goto(url)

    def get_current_url(self) -> str:
        return self.page.url
