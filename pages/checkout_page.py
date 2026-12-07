import allure
from pages.base_page import BasePage


class CheckoutPage(BasePage):
    def __init__(self, page):
        super().__init__(page)
        self.checkout_button = page.locator("[data-test='checkout']")
        self.first_name_input = page.locator("[data-test='firstName']")
        self.last_name_input = page.locator("[data-test='lastName']")
        self.postal_code_input = page.locator("[data-test='postalCode']")
        self.continue_button = page.locator("[data-test='continue']")
        self.finish_button = page.locator("[data-test='finish']")
        self.complete_header = page.locator(".complete-header")
        # Локаторы расчета стоимости заказа на шаге Checkout: Overview
        self.subtotal_label = page.locator(".summary_subtotal_label")
        self.tax_label = page.locator(".summary_tax_label")
        self.total_label = page.locator(".summary_total_label")

    @allure.step("Нажать кнопку Checkout в корзине")
    def start_checkout(self):
        self.checkout_button.click()

    @allure.step("Заполнить данные покупателя: {first_name} {last_name}, индекс {postal_code}")
    def fill_customer_info(self, first_name: str, last_name: str, postal_code: str):
        self.first_name_input.fill(first_name)
        self.last_name_input.fill(last_name)
        self.postal_code_input.fill(postal_code)
        self.continue_button.click()

    def get_order_totals(self) -> tuple[float, float, float]:
        """Возвращает кортеж (сумма_товаров, налог, итоговая_сумма)."""
        subtotal = float(self.subtotal_label.inner_text().split("$")[1])
        tax = float(self.tax_label.inner_text().split("$")[1])
        total = float(self.total_label.inner_text().split("$")[1])
        return subtotal, tax, total

    @allure.step("Подтвердить оформление заказа (Finish)")
    def finish_order(self):
        self.finish_button.click()

    def get_complete_message(self) -> str:
        return self.complete_header.inner_text()
