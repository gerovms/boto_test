Инструкция к запуску проекта:

1. Установка окружения и подготовка тестов

```bash
python -m venv venv
. venv/Scripts/activate
python -m pip install -U pip
pip install ".[test]"
```

2. Запуск проекта

```bash
uvicorn main:app --reload
```

3. Запуск автотестов

```bash
pytest
```
