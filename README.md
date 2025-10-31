# Playwright + Pytest + Allure (Docker)

Быстрый запуск e2e-тестов в Docker с генерацией отчёта Allure и просмотром в браузере.

## Требования
- Docker Desktop (Windows)
- Интернет при первом запуске (для загрузки образов)

---

## 🚀 Запуск (Windows PowerShell — всё одной командой)

Команда ниже:
1) запускает тесты,
2) генерирует отчёт Allure,
3) публикует его на `http://localhost:8000/`.

Чтобы остановить контейнер с отчётом — нажмите **Ctrl+C** (контейнер удалится благодаря `--rm`).

```powershell
docker run -it --rm -p 8000:8000 `
  -v "${PWD}\allure-results:/app/allure-results" `
  ghcr.io/alexandrsozin/ef:latest `
  bash -lc "pytest -q ef_test_main_pages --alluredir=/app/allure-results && allure generate /app/allure-results -o /app/allure-report --clean && python -m http.server --directory /app/allure-report 8000"
