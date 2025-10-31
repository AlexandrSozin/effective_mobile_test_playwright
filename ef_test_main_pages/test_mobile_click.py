
import allure
from conftest import mobile_main_page
import re
import pytest

# (имя атрибута локатора в MainPage, ожидаемый полный URL, имя пункта меню)
CASES = [
    ("head_about",    "https://effective-mobile.ru/#about", "о нас"),
    ("head_moreinfo", "https://effective-mobile.ru/#moreinfo", "Услуги"),
    ("head_cases",    "https://effective-mobile.ru/#cases", "Проекты"),
    ("head_reviews",  "https://effective-mobile.ru/#Reviews", "Отзывы"),
    ("head_contacts", "https://effective-mobile.ru/#contacts", "Котакты"),
]

@pytest.mark.parametrize("attr,expected_url,names", CASES, ids=[c[0] for c in CASES])
def test_mobile_header_links(mobile_main_page, attr, expected_url, names):

    # Создаём локатор по имени атрибута из POM (например, mobile_main_page.head_about)
    locator = getattr(mobile_main_page, attr)
    with allure.step(f"Клик по пункту меню: {names} {attr}"):
        locator.first.click()
        # Скрин после клика
        png = mobile_main_page.page.screenshot(full_page=False)
        allure.attach(png, name=f"{names} {attr}-after-click", attachment_type=allure.attachment_type.PNG)

    # Готовим паттерн для ожидания/проверки URL:
    # re.escape — экранирует спецсимволы; "/?$" — допускаем опциональный завершающий слэш
    pattern = re.compile(re.escape(expected_url) + r"/?$")

    # Шаг Allure: ждём, пока URL страницы станет ожидаемым
    with allure.step(f"Ожидание URL: {expected_url}"):
        mobile_main_page.page.wait_for_url(pattern)

        # Прикладываем фактический URL как текст
        allure.attach(mobile_main_page.page.url, name="Текущий URL", attachment_type=allure.attachment_type.TEXT)

    # Шаг Allure: финальная валидация URL тем же regex (даст понятный фейл в отчёте pytest)
    with allure.step("Проверка соответствия URL ожидаемому"):
        assert pattern.search(mobile_main_page.page.url)

