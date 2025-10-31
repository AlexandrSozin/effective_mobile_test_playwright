import re
from playwright.sync_api import Page

class MainPage:
    def __init__(self, page:Page):
        self.page = page

        # Ниже — локаторы пунктов меню в шапке сайта.
        # Ищем <a> с классом tn-atom и конкретным href-якорем,
        # дополнительно фильтруем по тексту через regex (без учёта регистра)
        self.head_about = page.locator('a.tn-atom[href="#about"]', has_text=re.compile("О нас", re.I ))
        self.head_moreinfo = page.locator('a.tn-atom[href="#moreinfo"]', has_text=re.compile("Услуги", re.I ))
        self.head_cases = page.locator('a.tn-atom[href="#cases"]', has_text=re.compile("Проекты", re.I))
        self.head_reviews = page.locator('a.tn-atom[href="#Reviews"]', has_text=re.compile("Отзывы", re.I))
        self.head_contacts = page.locator('a.tn-atom[href="#contacts"]', has_text=re.compile("Контакты", re.I))
        self.error_message = page.locator('CSS-селектор ошибки')

    def navigate(self):
        """Открывает главную страницу тестируемого сайта."""
        self.page.goto("https://effective-mobile.ru/")


    def get_error_message(self):
        """Возвращает текст сообщения об ошибке."""
        return self.error_message.inner_text()

