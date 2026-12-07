import allure
from pages.base_page import BasePage


class InventoryPage(BasePage):
    def __init__(self, page):
        super().__init__(page)
        self.page_title = page.locator(".title")
        self.inventory_items = page.locator(".inventory_item")
        self.item_names = page.locator(".inventory_item_name")
        self.item_prices = page.locator(".inventory_item_price")
        self.sort_dropdown = page.locator("[data-test='product-sort-container']")
        self.cart_badge = page.locator(".shopping_cart_badge")
        self.cart_link = page.locator(".shopping_cart_link")
        self.burger_menu_btn = page.locator("#react-burger-menu-btn")
        self.menu_wrap = page.locator(".bm-menu-wrap")
        self.logout_link = page.locator("[data-test='logout-sidebar-link']")
        self.details_name = page.locator(".inventory_details_name")
        self.details_price = page.locator(".inventory_details_price")

    def get_title_text(self) -> str:
        return self.page_title.inner_text()

    def get_items_count(self) -> int:
        self.inventory_items.first.wait_for(state="visible")
        return self.inventory_items.count()

    @allure.step("Сортировка товаров по значению '{option_value}'")
    def sort_by(self, option_value: str):
        self.sort_dropdown.select_option(option_value)

    def get_all_item_names(self) -> list[str]:
        return self.item_names.all_inner_texts()

    def get_all_item_prices(self) -> list[float]:
        raw_prices = self.item_prices.all_inner_texts()
        return [float(price.replace("$", "")) for price in raw_prices]

    @allure.step("Открыть карточку товара '{product_name}'")
    def open_item_details(self, product_name: str):
        self.page.locator(".inventory_item_name", has_text=product_name).click()

    def get_details_item_info(self) -> tuple[str, float]:
        name = self.details_name.inner_text()
        price = float(self.details_price.inner_text().replace("$", ""))
        return name, price

    @allure.step("Добавить товар '{item_slug}' в корзину")
    def add_item_to_cart(self, item_slug: str):
        self.page.locator(f"[data-test='add-to-cart-{item_slug}']").click()

    @allure.step("Удалить товар '{item_slug}' из корзины")
    def remove_item_from_cart(self, item_slug: str):
        self.page.locator(f"[data-test='remove-{item_slug}']").click()

    def get_cart_badge_count(self) -> int:
        if self.cart_badge.is_visible():
            return int(self.cart_badge.inner_text())
        return 0

    @allure.step("Перейти в корзину")
    def open_cart(self):
        self.cart_link.click()

    @allure.step("Выйти из учетной записи (Logout)")
    def logout(self):
        self.burger_menu_btn.wait_for(state="visible")
        self.burger_menu_btn.click()
        if self.menu_wrap.get_attribute("aria-hidden") == "true":
            self.burger_menu_btn.click()
        self.logout_link.wait_for(state="visible")
        self.logout_link.click()
