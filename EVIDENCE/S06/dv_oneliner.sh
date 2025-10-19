#!/bin/bash
# S06 Developer Verification (DV) One-Liner
# Этот скрипт выполняет все необходимые шаги для проверки безопасности приложения

set -e  # Прерывать выполнение при ошибках

echo "=== S06 Developer Verification ==="
echo ""

# Шаг 1: Проверка/создание виртуального окружения
echo "[1/4] Checking virtual environment..."
if [ ! -d ".venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv .venv
fi

# Шаг 2: Установка зависимостей
echo "[2/4] Installing dependencies..."
. .venv/bin/activate
pip install -q -r requirements.txt

# Шаг 3: Инициализация базы данных
echo "[3/4] Initializing database..."
python scripts/init_db.py

# Шаг 4: Запуск тестов безопасности
echo "[4/4] Running security tests..."
python -m pytest -v

echo ""
echo "=== DV Complete ==="
echo "All security tests passed!"
