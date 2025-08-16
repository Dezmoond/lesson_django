# 🚀 Быстрый старт

## Установка и запуск

### 1. Клонирование и настройка
```bash
# Клонирование репозитория
git clone <repository-url>
cd jango/blog

# Установка зависимостей
pip install -r requirements.txt

# Применение миграций
python manage.py migrate

# Создание суперпользователя
python manage.py createsuperuser
```

### 2. Запуск сервера
```bash
python manage.py runserver
```

### 3. Доступные URL
- **Главная страница**: http://127.0.0.1:8000/
- **API Root**: http://127.0.0.1:8000/api/
- **API Демо**: http://127.0.0.1:8000/api-demo/
- **Управление токенами**: http://127.0.0.1:8000/token-management/
- **Админка**: http://127.0.0.1:8000/admin/

## Быстрое тестирование API

### 1. Получение токена
```bash
curl -X POST http://127.0.0.1:8000/api/tokens/login/ \
     -H "Content-Type: application/json" \
     -d '{"username":"your_username","password":"your_password"}'
```

### 2. Использование токена
```bash
# Получение списка событий
curl -H "Authorization: Token YOUR_TOKEN" \
     http://127.0.0.1:8000/api/events/

# Создание нового события
curl -X POST \
     -H "Authorization: Token YOUR_TOKEN" \
     -H "Content-Type: application/json" \
     -d '{"name":"Тестовое событие","description":"Описание","date":"2024-12-25"}' \
     http://127.0.0.1:8000/api/events/
```

## Генерация тестовых данных

```bash
# Создание 20 новостей
python manage.py generate_news --count 20
```

## Основные команды

```bash
# Запуск тестов
python manage.py test api.tests

# Простой тест API
python simple_api_test.py

# Проверка изображений
python manage.py check_images
```

## Структура веток

- `main` - основная ветка
- `api-integration` - интеграция Django REST Framework
- `api-auth-permissions` - система авторизации и прав доступа

## Документация

- `API_README.md` - полная документация API
- `API_AUTH_README.md` - документация авторизации
- `FINAL_PROJECT_SUMMARY.md` - итоговая сводка проекта

## Поддержка

При возникновении проблем:
1. Проверьте, что все зависимости установлены
2. Убедитесь, что миграции применены
3. Проверьте логи сервера
4. Обратитесь к документации

**Удачного использования!** 🎉
