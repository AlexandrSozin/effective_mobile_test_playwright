import pytest
from playwright.sync_api import Page
from ef_pages.mobile_main_page import MainPageMobile
from ef_pages.main_page_click import MainPage




@pytest.fixture(scope="function")
def main_page(context) -> MainPage:
    page: Page = context.new_page()

    # page — это уже поднятая вкладка (browser.new_page()), даёт pytest-playwrigh
    mp = MainPage(page)

    # Открываем стартовый URL перед каждым тестом/параметром,
    # чтобы все прогоны начинались с одинакового состояния
    mp.navigate()

    # Возвращаем POM в тест
    return mp
    page.close()

# Мобилка: отдельный контекст с эмуляцией устройства + своя вкладка
@pytest.fixture(scope="function")
def mobile_main_page(browser, playwright):

    # Эмуляция реального девайса (viewPort, UA, DPR, touch и т.п.)
    device = playwright.devices["iPhone 13 Pro"]
    ctx = browser.new_context(**device)
    page = ctx.new_page()
    mp = MainPageMobile(page)

    # Открываем стартовый URL перед каждым тестом/параметром,
    # чтобы все прогоны начинались с одинакового состояния
    mp.navigate()

    #Кликаем на меню(бургер) для его расскрытия
    mp.burger.first.click()



    try:
        yield mp
    finally:
        #Гарантированная уборка ресурсов даже при фейле
        try:
            if not page.is_closed():
                page.close()
        finally:
            ctx.close()