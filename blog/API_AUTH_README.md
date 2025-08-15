# API Авторизация и Права Доступа

## Обзор

В данном проекте реализована полная система авторизации и прав доступа для Django REST Framework API с использованием токенов.

## Реализованные функции

### 1. Настройки авторизации в settings.py

```python
REST_FRAMEWORK = {
    'DEFAULT_PERMISSION_CLASSES': [
        'rest_framework.permissions.IsAuthenticatedOrReadOnly',
    ],
    'DEFAULT_AUTHENTICATION_CLASSES': [
        'rest_framework.authentication.TokenAuthentication',
        'rest_framework.authentication.SessionAuthentication',
        'rest_framework.authentication.BasicAuthentication',
    ],
    'DEFAULT_THROTTLE_CLASSES': [
        'rest_framework.throttling.AnonRateThrottle',
        'rest_framework.throttling.UserRateThrottle'
    ],
    'DEFAULT_THROTTLE_RATES': {
        'anon': '100/hour',
        'user': '1000/hour'
    },
}
```

### 2. Кастомные права доступа

Созданы следующие классы прав доступа в `api/permissions.py`:

#### `IsEventOwnerOrReadOnly`
- **Чтение**: разрешено всем
- **Запись**: только создателю события
- **Применение**: ViewSet событий

#### `CanPublishNews`
- **Чтение**: разрешено всем
- **Создание**: только авторизованным пользователям
- **Редактирование**: только автору или администраторам
- **Применение**: ViewSet новостей

#### `IsAuthenticatedOrReadOnlyForVenues`
- **Чтение**: разрешено всем
- **Запись**: только авторизованным пользователям
- **Применение**: ViewSet площадок

#### `IsAuthenticatedOrReadOnlyForEnsembles`
- **Чтение**: разрешено всем
- **Запись**: только авторизованным пользователям
- **Применение**: ViewSet коллективов

#### `UserProfilePermission`
- **Чтение**: разрешено всем
- **Запись**: только владельцу профиля или администраторам
- **Применение**: ViewSet пользователей

### 3. Токен-авторизация

#### API эндпоинты для токенов:

- `POST /api/tokens/login/` - Получение токена по логину/паролю
- `POST /api/tokens/obtain_token/` - Альтернативный способ получения токена
- `POST /api/tokens/refresh_token/` - Обновление токена
- `DELETE /api/tokens/revoke_token/` - Отзыв токена
- `GET /api/tokens/token_info/` - Информация о текущем токене

#### Пример использования:

```bash
# Получение токена
curl -X POST http://127.0.0.1:8000/api/tokens/login/ \
     -H "Content-Type: application/json" \
     -d '{"username":"user","password":"pass"}'

# Использование токена
curl -H "Authorization: Token YOUR_TOKEN" \
     http://127.0.0.1:8000/api/events/
```

### 4. Веб-интерфейс для управления токенами

Создана страница `/token-management/` с функциями:
- Просмотр текущего токена
- Создание нового токена
- Обновление токена
- Удаление токена
- Копирование токена в буфер обмена
- Примеры использования API

### 5. Применение прав к ViewSets

#### EventViewSet
```python
permission_classes = [IsEventOwnerOrReadOnly]
```

#### NewsViewSet
```python
permission_classes = [CanPublishNews]
```

#### VenueViewSet
```python
permission_classes = [IsAuthenticatedOrReadOnlyForVenues]
```

#### EnsembleViewSet
```python
permission_classes = [IsAuthenticatedOrReadOnlyForEnsembles]
```

#### CustomUserViewSet
```python
permission_classes = [UserProfilePermission]
```

### 6. Ограничения скорости запросов

- **Анонимные пользователи**: 100 запросов в час
- **Авторизованные пользователи**: 1000 запросов в час

## Тестирование

### Созданные тесты

1. **APIAuthenticationTestCase** - тесты авторизации
2. **EventPermissionsTestCase** - тесты прав для событий
3. **NewsPermissionsTestCase** - тесты прав для новостей
4. **UserPermissionsTestCase** - тесты прав для пользователей
5. **APIRateLimitTestCase** - тесты ограничений скорости

### Запуск тестов

```bash
# Все тесты API
python manage.py test api.tests

# Конкретный тест
python manage.py test api.tests.APIAuthenticationTestCase
```

## Безопасность

### Реализованные меры безопасности:

1. **Токен-авторизация** - безопасная аутентификация
2. **Права доступа на уровне объектов** - пользователи могут редактировать только свои данные
3. **Ограничения скорости** - защита от DDoS атак
4. **Валидация данных** - проверка входных данных
5. **CSRF защита** - для веб-интерфейса

### Рекомендации по безопасности:

1. Используйте HTTPS в продакшене
2. Регулярно обновляйте токены
3. Ограничивайте доступ к API по IP при необходимости
4. Мониторьте использование API
5. Используйте сложные пароли

## Использование

### Для разработчиков:

1. Получите токен через `/token-management/` или API
2. Используйте токен в заголовке `Authorization: Token YOUR_TOKEN`
3. Соблюдайте ограничения скорости запросов

### Для администраторов:

1. Управляйте правами пользователей через админку
2. Мониторьте использование API
3. При необходимости отзывайте токены

## Структура файлов

```
api/
├── permissions.py      # Кастомные права доступа
├── token_views.py      # ViewSet для управления токенами
├── views.py           # Основные ViewSets с правами
├── urls.py            # URL маршруты API
└── tests.py           # Тесты прав и авторизации

postapp/
├── views.py           # Views для управления токенами
├── urls.py            # URL маршруты для токенов
└── templates/
    └── postapp/
        └── token_management.html  # Веб-интерфейс токенов
```

## Заключение

Реализована полноценная система авторизации и прав доступа для API с:
- ✅ Токен-авторизацией
- ✅ Кастомными правами доступа
- ✅ Веб-интерфейсом управления токенами
- ✅ Ограничениями скорости
- ✅ Комплексными тестами
- ✅ Документацией

Система готова к использованию в продакшене с дополнительными мерами безопасности.
