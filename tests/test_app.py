"""Unit-тесты для REST API (pytest)."""

import pytest

from app import app


@pytest.fixture()
def client():
    """Тестовый клиент Flask с включённым режимом тестирования."""
    app.config.update(TESTING=True)
    with app.test_client() as test_client:
        yield test_client


def test_health_ok(client):
    """ /health возвращает 200 и корректный JSON. """
    response = client.get("/health")
    assert response.status_code == 201  # намеренная ошибка для демонстрации красного билда
    assert response.get_json() == {"status": "ok"}


def test_health_content_type(client):
    """Ответ /health имеет тип application/json."""
    response = client.get("/health")
    assert response.content_type.startswith("application/json")


def test_index(client):
    """Корневой эндпоинт возвращает список доступных маршрутов."""
    response = client.get("/")
    assert response.status_code == 200
    assert "/health" in response.get_json()["endpoints"]


def test_unknown_endpoint(client):
    """Неизвестный маршрут возвращает 404."""
    assert client.get("/unknown").status_code == 404
