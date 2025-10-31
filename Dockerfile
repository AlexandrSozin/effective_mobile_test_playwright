

FROM python:3.10-slim-bookworm

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_NO_CACHE_DIR=1 \
    PLAYWRIGHT_BROWSERS_PATH=/ms-playwright

# 1) системные библиотеки
RUN apt-get update && apt-get install -y --no-install-recommends \
    ca-certificates curl git \
    libnss3 libx11-6 libx11-xcb1 libxcomposite1 libxcursor1 libxi6 \
    libxdamage1 libxext6 libxtst6 libdrm2 libgbm1 libxfixes3 libglib2.0-0 \
    libxrandr2 libpangocairo-1.0-0 libpango-1.0-0 \
    libcairo2 libatk1.0-0 libatk-bridge2.0-0 libgtk-3-0 \
    libjpeg62-turbo libpng16-16 fonts-liberation \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app
# 2) зависимости Python
COPY requirements.txt .
RUN pip install -r requirements.txt
RUN apt-get update && apt-get install -y --no-install-recommends \
      openjdk-17-jre-headless unzip wget \
  && rm -rf /var/lib/apt/lists/* \
  && wget -q https://repo.maven.apache.org/maven2/io/qameta/allure/allure-commandline/2.29.0/allure-commandline-2.29.0.zip \
  && unzip -q allure-commandline-2.29.0.zip -d /opt \
  && ln -s /opt/allure-2.29.0/bin/allure /usr/local/bin/allure \
  && rm allure-commandline-2.29.0.zip

# 3) (root) ставим браузеры + их deps
RUN python -m playwright install --with-deps chromium

# 4) только теперь создаём пользователя и переключаемся
RUN useradd -ms /bin/bash pwuser && \
    mkdir -p /ms-playwright /app/allure-results /app/allure-report && \
    chown -R pwuser:pwuser /ms-playwright /app
USER pwuser

# 5) код проекта
COPY --chown=pwuser:pwuser . .

LABEL org.opencontainers.image.source https://github.com/AlexandrSozin/ef

CMD ["pytest","-q","ef_test_main_pages","--alluredir=/app/allure-results"]
