# Отчёт о патчах безопасности S06

---

## Выполненные задачи

### 1. Параметризация SQL запросов (защита от SQL Injection)

**Файлы:** [app/db.py](../../app/db.py), [app/main.py](../../app/main.py)

**Изменения:**

- Обновлены функции `query()` и `query_one()` для поддержки параметризованных запросов
- Все SQL запросы в эндпоинтах `/search` и `/login` переведены на параметризацию
- Использован placeholder `?` вместо string formatting

**До:**

```python
sql = f"SELECT id, username FROM users WHERE username = '{payload.username}' AND password = '{payload.password}'"
```

**После:**

```python
sql = "SELECT id, username FROM users WHERE username = ? AND password = ?"
row = query_one(sql, (payload.username, payload.password))
```

---

### 2. Устранение XSS уязвимостей в шаблонах

**Файлы:** [app/templates/index.html](../../app/templates/index.html)

**Изменения:**

- Удалён небезопасный фильтр `|safe` из Jinja2 шаблона
- Включено автоматическое экранирование HTML

**До:**

```html
<div id="message">{{ message|safe }}</div>
```

**После:**

```html
<div id="message">{{ message }}</div>
```

---

### 3. Усиление валидации входных данных

**Файлы:** [app/models.py](../../app/models.py), [app/main.py](../../app/main.py)

**Изменения:**

#### app/models.py:

- Добавлены ограничения длины полей (3-50 для username, 1-100 для password)
- Добавлена валидация формата username (только буквенно-цифровые символы и underscore)
- Использован Pydantic validator для проверки паттерна

#### app/main.py:

- Добавлена проверка длины поискового запроса (макс. 100 символов)
- Добавлена обработка ошибок валидации с HTTP 422

---

### 4. Все тесты проходят успешно

**Результаты тестов:**

```
tests/test_login_sql_injection.py::test_login_should_not_allow_sql_injection PASSED
tests/test_search_sql_like.py::test_search_should_not_return_all_on_injection PASSED
tests/test_xss_escaping.py::test_echo_should_escape_script_tags PASSED

========================= 3 passed, 1 warning in 0.23s =========================
```

**Обновлённые тесты:**

- Тест SQL injection теперь принимает как 401 (неверные данные), так и 422 (ошибка валидации)

---

### 5. One-liner

**Файл:** [EVIDENCE/S06/dv_oneliner.sh](dv_oneliner.sh)

**Использование:**

```bash
./EVIDENCE/S06/dv_oneliner.sh
```

**Или сокращённый вариант:**

```bash
. .venv/bin/activate && pip install -q -r requirements.txt && python scripts/init_db.py && python -m pytest -v
```

**Скрипт выполняет:**

1. Проверку/создание виртуального окружения
2. Установку зависимостей
3. Инициализацию базы данных
4. Запуск тестов безопасности

---

## Запуск приложения

```bash
. .venv/bin/activate
pip install -r requirements.txt
python scripts/init_db.py
uvicorn app.main:app --reload
```

---
