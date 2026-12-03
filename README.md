# Разработка фреймворка автоматизированного тестирования UI веб-приложения SauceDemo и REST API сервиса ReqRes

Дипломный проект по курсу **Python QA Engineer (OTUS)**.

## Стек технологий
* **Язык:** Python 3.12+
* **Тестовый фреймворк:** Pytest
* **UI-автоматизация:** Playwright (паттерн Page Object Model)
* **API-автоматизация:** Requests + Pydantic (валидация JSON-схем)
* **Отчетность:** Allure Report (шаги, логи, тела запросов/ответов, скриншоты и HTML при падении)
* **CI/CD и контейнеризация:** Jenkins (`Jenkinsfile`), GitHub Actions, Docker (`Dockerfile`)

## Структура проекта
```text
├── api/                     # Слой работы с REST API (ReqRes)
│   ├── client.py            # HTTP-клиент с авто-логированием в Allure
│   └── models.py            # Pydantic-модели для валидации ответов
├── pages/                   # Page Object модели для UI (SauceDemo)
│   ├── base_page.py         # Базовый класс страницы
│   ├── login_page.py        # Страница авторизации
│   ├── inventory_page.py    # Каталог товаров и корзина
│   └── checkout_page.py     # Оформление заказа
├── tests/
│   ├── conftest.py          # Фикстуры (Playwright, API-клиент, негативная фикстура, хук скриншотов)
│   ├── api/                 # 26 API-тестов (CRUD, регистрация, авторизация, негативные проверки)
│   └── ui/                  # 11 UI-тестов (10 позитивных/негативных + 1 специально падающий тест)
├── Dockerfile               # Образ для запуска тестов в контейнере
├── Jenkinsfile              # Декларативный пайплайн для Jenkins
├── pytest.ini               # Конфигурация Pytest и маркеров
└── requirements.txt         # Зависимости проекта
```

## Локальный запуск

1. **Клонировать репозиторий и перейти в папку проекта:**
   ```bash
   git clone https://github.com
   cd saucedemo-reqres-autotests
   ```

2. **Создать и активировать виртуальное окружение:**
   ```bash
   python -m venv .venv
   # Windows:
   .venv\Scripts\activate
   # Linux / macOS:
   source .venv/bin/activate
   ```

3. **Установить зависимости и браузер Chromium:**
   ```bash
   pip install -r requirements.txt
   playwright install chromium
   ```

4. **Запустить тесты:**
   * Все тесты (API + UI): `pytest`
   * Только API-тесты (26 шт.): `pytest -m api`
   * Только UI-тесты (11 шт.): `pytest -m ui`

5. **Сгенерировать и открыть отчет Allure:**
   ```bash
   allure serve allure-results
   ```

## Запуск в Docker
```bash
docker build -t saucedemo-reqres-tests .
docker run --rm -v \${PWD}/allure-results:/app/allure-results saucedemo-reqres-tests
```

