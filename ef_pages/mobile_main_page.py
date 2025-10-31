import re
from playwright.sync_api import Page

class MainPageMobile:
    def __init__(self, page: Page):
        self.page = page

        # Локаторы мобильного меню (пример для Tilda)

        self.burger = page.get_by_role("button", name="Навигационное меню")
        self.menu = page.locator('.t450__list.t-menu__list')

        self.head_about = self.menu.locator('a.t-menu__link-item[href="#about"]', has_text=re.compile(r"о\s*нас", re.I))
        self.head_moreinfo = self.menu.locator('a.t-menu__link-item[href="#moreinfo"]',
                                               has_text=re.compile(r"услуги", re.I))
        self.head_cases = self.menu.locator('a.t-menu__link-item[href="#cases"]', has_text=re.compile(r"кейсы", re.I))
        self.head_reviews = self.menu.locator('a.t-menu__link-item[href="#Reviews"]',
                                              has_text=re.compile(r"отзывы", re.I))
        self.head_contacts = self.menu.locator('a.t-menu__link-item[href="#contacts"]',
                                               has_text=re.compile(r"контакты", re.I))

        self.error_message = page.locator('CSS-селектор ошибки')

    def navigate(self):
        self.page.goto("https://effective-mobile.ru/")




    def mobile_get_error_message(self):
        """Возвращает текст сообщения об ошибке."""
        return self.error_message.inner_text()