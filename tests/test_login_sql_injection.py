
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_login_should_not_allow_sql_injection():
    # Ожидаем, что вход с username, содержащим SQL-комментарий, должен БЫТЬ запрещён.
    # Валидация отклоняет недопустимые символы (422) или вход не проходит (401).
    payload = {"username": "admin'-- ", "password": "x"}
    resp = client.post("/login", json=payload)
    assert resp.status_code in [401, 422], "SQLi-байпас логина должен быть закрыт (валидация 422 или неверные данные 401)"
