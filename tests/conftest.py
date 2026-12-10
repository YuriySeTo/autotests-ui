import pytest
from playwright.sync_api import Page, Playwright


# 1. Фикстура для регистрации (scope session, ничего не возвращает)
@pytest.fixture(scope="session")
def initialize_browser_state(playwright: Playwright):
    browser = playwright.chromium.launch()
    page = browser.new_page()
    page.goto("https://nikita-filonov.github.io/qa-automation-engineer-ui-course/#/auth/registration")

    page.get_by_test_id('registration-form-email-input').locator('input').fill('user.name@gmail.com')
    page.get_by_test_id('registration-form-username-input').locator('input').fill('username')
    page.get_by_test_id('registration-form-password-input').locator('input').fill('password')
    page.get_by_test_id('registration-page-registration-button').click()

    # Сохраняем состояние, НИЧЕГО НЕ ВОЗВРАЩАЕМ (как требует задание)
    page.context.storage_state(path="browser-state.json")
    browser.close()


# 2. Фикстура для страницы с авторизацией (scope function)
@pytest.fixture
def chromium_page_with_state(initialize_browser_state, playwright: Playwright) -> Page:
    # Берем сохраненный файл и открываем новую страницу с этими куками
    browser = playwright.chromium.launch()
    context = browser.new_context(storage_state="browser-state.json")
    page = context.new_page()

    yield page  # Отдаем страницу в тест

    # После теста закрываем браузер
    browser.close()