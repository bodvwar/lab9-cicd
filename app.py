"""Простой REST API для демонстрации CI/CD-конвейера."""

from flask import Flask, jsonify

app = Flask(__name__)


@app.get("/")
def index():
    """Возвращает справку о доступных эндпоинтах."""
    return jsonify({
        "service": "ci-cd-demo",
        "endpoints": ["/health"],
    })


@app.get("/health")
def health():
    """Эндпоинт проверки работоспособности сервиса."""
    return jsonify({"status": "ok"}), 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
