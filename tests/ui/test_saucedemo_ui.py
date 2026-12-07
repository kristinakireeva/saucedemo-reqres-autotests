import allure
import pytest
from playwright.sync_api import expect
from pages.checkout_page import CheckoutPage
from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage


@allure.epic("Web UI SauceDemo")
@allure.feature("Авторизация, каталог и оформление заказа")
@pytest.mark.ui
class TestSauceDemoUI:

    @allure.title("Успешная авторизация стандартного пользователя")
    def test_successful_login(self, page):
        login_page = LoginPage(page)
        inventory_page = InventoryPage(page)

        login_page.open()
        login_page.login("standard_user", "secret_sauce")

        with allure.step("Проверка перехода в каталог товаров"):
            assert "/inventory.html" in inventory_page.get_current_url()
            assert inventory_page.get_title_text() == "Products"

    @allure.title("Авторизация заблокированного пользователя (locked_out_user)")
    def test_locked_out_user_login(self, page):
        login_page = LoginPage(page)

        login_page.open()
        login_page.login("locked_out_user", "secret_sauce")

        with allure.step("Проверка сообщения о блокировке пользователя"):
            assert "Sorry, this user has been locked out." in login_page.get_error_text()

    @allure.title("Авторизация с неверным паролем")
    def test_invalid_password_login(self, page):
        login_page = LoginPage(page)

        login_page.open()
        login_page.login("standard_user", "wrong_password")

        with allure.step("Проверка сообщения об ошибке входа"):
            assert "Username and password do not match" in login_page.get_error_text()

    @allure.title("Проверка отображения 6 карточек товаров в каталоге")
    def test_inventory_items_count(self, page):
        login_page = LoginPage(page)
        inventory_page = InventoryPage(page)

        login_page.open()
        login_page.login("standard_user", "secret_sauce")

        with allure.step("Проверка количества товаров на странице"):
            assert inventory_page.get_items_count() == 6

    @allure.title("Переход на страницу конкретного товара и проверка его названия и цены")
    def test_product_details_page(self, page):
        login_page = LoginPage(page)
        inventory_page = InventoryPage(page)

        login_page.open()
        login_page.login("standard_user", "secret_sauce")
        inventory_page.open_item_details("Sauce Labs Backpack")

        with allure.step("Проверка URL карточки товара, названия и стоимости"):
            assert "/inventory-item.html" in inventory_page.get_current_url()
            name, price = inventory_page.get_details_item_info()
            assert name == "Sauce Labs Backpack"
            assert price == 29.99

    @allure.title("Сортировка товаров по цене: от низкой к высокой (lohi)")
    def test_sort_items_by_price_low_to_high(self, page):
        login_page = LoginPage(page)
        inventory_page = InventoryPage(page)

        login_page.open()
        login_page.login("standard_user", "secret_sauce")
        inventory_page.sort_by("lohi")

        with allure.step("Проверка, что цены отсортированы по возрастанию"):
            prices = inventory_page.get_all_item_prices()
            assert prices == sorted(prices)

    @allure.title("Сортировка товаров по названию: от Z до A (za)")
    def test_sort_items_by_name_z_to_a(self, page):
        login_page = LoginPage(page)
        inventory_page = InventoryPage(page)

        login_page.open()
        login_page.login("standard_user", "secret_sauce")
        inventory_page.sort_by("za")

        with allure.step("Проверка, что названия отсортированы в обратном алфавитном порядке"):
            names = inventory_page.get_all_item_names()
            assert names == sorted(names, reverse=True)

    @allure.title("Добавление двух товаров в корзину и проверка счетчика")
    def test_add_items_to_cart(self, page):
        login_page = LoginPage(page)
        inventory_page = InventoryPage(page)

        login_page.open()
        login_page.login("standard_user", "secret_sauce")
        inventory_page.add_item_to_cart("sauce-labs-backpack")
        inventory_page.add_item_to_cart("sauce-labs-bike-light")

        with allure.step("Проверка, что на иконке корзины отображается число 2"):
            assert inventory_page.get_cart_badge_count() == 2

    @allure.title("Удаление товара из корзины со страницы каталога")
    def test_remove_item_from_cart(self, page):
        login_page = LoginPage(page)
        inventory_page = InventoryPage(page)

        login_page.open()
        login_page.login("standard_user", "secret_sauce")
        inventory_page.add_item_to_cart("sauce-labs-backpack")
        assert inventory_page.get_cart_badge_count() == 1

        inventory_page.remove_item_from_cart("sauce-labs-backpack")

        with allure.step("Проверка, что счетчик корзины исчез (равен 0)"):
            assert inventory_page.get_cart_badge_count() == 0

    @allure.title("Проверка расчета суммы заказа с учетом налога при оформлении (Checkout)")
    def test_checkout_total_price_calculation(self, page):
        login_page = LoginPage(page)
        inventory_page = InventoryPage(page)
        checkout_page = CheckoutPage(page)

        login_page.open()
        login_page.login("standard_user", "secret_sauce")
        # Добавляем два товара: $29.99 и $9.99
        inventory_page.add_item_to_cart("sauce-labs-backpack")
        inventory_page.add_item_to_cart("sauce-labs-bike-light")
        inventory_page.open_cart()

        checkout_page.start_checkout()
        checkout_page.fill_customer_info("Kristina", "Kireeva", "344000")

        with allure.step("Проверка суммы товаров ($39.98), налога 8% ($3.20) и итога ($43.18)"):
            subtotal, tax, total = checkout_page.get_order_totals()
            assert subtotal == 39.98
            assert tax == round(subtotal * 0.08, 2)
            assert total == round(subtotal + tax, 2)

    @allure.title("Полный сквозной сценарий (E2E): покупка товара и оформление заказа")
    def test_full_checkout_flow(self, page):
        login_page = LoginPage(page)
        inventory_page = InventoryPage(page)
        checkout_page = CheckoutPage(page)

        login_page.open()
        login_page.login("standard_user", "secret_sauce")
        inventory_page.add_item_to_cart("sauce-labs-backpack")
        inventory_page.open_cart()

        checkout_page.start_checkout()
        checkout_page.fill_customer_info("Kristina", "Kireeva", "344000")
        checkout_page.finish_order()

        with allure.step("Проверка сообщения об успешном оформлении заказа"):
            assert checkout_page.get_complete_message() == "Thank you for your order!"

    @allure.title("Выход из системы через боковое меню (Logout)")
    def test_logout(self, page):
        login_page = LoginPage(page)
        inventory_page = InventoryPage(page)

        login_page.open()
        login_page.login("standard_user", "secret_sauce")
        inventory_page.logout()

        with allure.step("Проверка возврата на страницу авторизации"):
            expect(login_page.login_button).to_be_visible()

    @allure.title("Специально падающий тест для демонстрации скриншота и отчета Allure")
    def test_intentional_failure_demo(self, page):
        login_page = LoginPage(page)
        inventory_page = InventoryPage(page)

        login_page.open()
        login_page.login("standard_user", "secret_sauce")

        with allure.step("Заведомо неверная проверка заголовка страницы для генерации скриншота"):
            assert inventory_page.get_title_text() == "Wrong Title For Demo"
