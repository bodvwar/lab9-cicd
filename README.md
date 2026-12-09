# Лабораторная работа 9 — Continuous Integration (CI) и Continuous Delivery (CD)

Вариант 1: GitHub Actions + Python/Flask.

## Структура проекта

```
lab9/
├── app.py                          # REST API на Flask (/health)
├── tests/test_app.py               # unit-тесты на pytest
├── requirements.txt                # runtime-зависимости
├── requirements-dev.txt            # зависимости для CI (pytest, flake8)
├── .flake8                         # настройки линтера
├── pytest.ini                      # путь импорта для pytest в CI
├── Dockerfile                      # сборка Docker-образа
└── .github/workflows/ci-cd.yml     # конвейер GitHub Actions
```

Отчёт и скриншоты запусков хранятся локально и в репозиторий не включаются.

## Локальный запуск

```bat
py -3.12 -m venv .venv
.venv\Scripts\activate
pip install -r requirements-dev.txt
pytest -v
flake8 app.py tests
python app.py
```

Проверка эндпоинта:

```bat
curl http://localhost:5000/health
```

Ожидаемый ответ: `{"status":"ok"}`.

## Контейнер

```bat
docker build -t lab9-cicd .
docker run --rm -p 5000:5000 lab9-cicd
```

## CI/CD

Workflow `.github/workflows/ci-cd.yml` запускается на `push` и `pull_request` в ветку `main` и выполняет:

1. `lint` — статический анализ кода (flake8);
2. `test` — unit-тесты (pytest) на Python 3.11 и 3.12;
3. `docker` — при push в `main` сборка образа и публикация в GitHub Container Registry.

Статус конвейера виден на вкладке **Actions** репозитория.
