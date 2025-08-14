# Django REST Framework API

Этот документ описывает API, созданное с помощью Django REST Framework для проекта блога.

## Установленные библиотеки

- `django-cleanup` - автоматическая очистка файлов при удалении объектов
- `djangorestframework` - создание REST API
- `django-filter` - фильтрация данных в API

## Структура API

### Базовый URL
```
/api/
```

### Доступные эндпоинты

#### 1. События (Events)
- `GET /api/events/` - список всех событий
- `POST /api/events/` - создание нового события
- `GET /api/events/{id}/` - получение конкретного события
- `PUT /api/events/{id}/` - обновление события
- `DELETE /api/events/{id}/` - удаление события

**Дополнительные эндпоинты:**
- `GET /api/events/upcoming/` - предстоящие события
- `GET /api/events/today/` - события на сегодня
- `GET /api/events/this_week/` - события на текущую неделю
- `GET /api/events/past/` - прошедшие события

**Фильтрация:**
- `?category=концерт` - фильтр по категории
- `?venue=1` - фильтр по площадке
- `?date=2024-01-01` - фильтр по дате
- `?search=концерт` - поиск по названию и описанию
- `?ordering=date` - сортировка

#### 2. Новости (News)
- `GET /api/news/` - список всех новостей
- `POST /api/news/` - создание новой новости
- `GET /api/news/{id}/` - получение конкретной новости
- `PUT /api/news/{id}/` - обновление новости
- `DELETE /api/news/{id}/` - удаление новости

**Дополнительные эндпоинты:**
- `GET /api/news/published/` - только опубликованные новости
- `GET /api/news/recent/?limit=5` - последние новости

**Фильтрация:**
- `?category=культура` - фильтр по категории
- `?is_published=true` - фильтр по статусу публикации
- `?author=1` - фильтр по автору
- `?search=заголовок` - поиск по заголовку и содержанию
- `?ordering=-published_at` - сортировка

#### 3. Площадки (Venues)
- `GET /api/venues/` - список всех площадок
- `POST /api/venues/` - создание новой площадки
- `GET /api/venues/{id}/` - получение конкретной площадки
- `PUT /api/venues/{id}/` - обновление площадки
- `DELETE /api/venues/{id}/` - удаление площадки

**Фильтрация:**
- `?search=название` - поиск по названию и адресу
- `?ordering=name` - сортировка

#### 4. Коллективы (Ensembles)
- `GET /api/ensembles/` - список всех коллективов
- `POST /api/ensembles/` - создание нового коллектива
- `GET /api/ensembles/{id}/` - получение конкретного коллектива
- `PUT /api/ensembles/{id}/` - обновление коллектива
- `DELETE /api/ensembles/{id}/` - удаление коллектива

**Фильтрация:**
- `?search=название` - поиск по названию и описанию
- `?ordering=name` - сортировка

#### 5. Пользователи (Users)
- `GET /api/users/` - список всех пользователей
- `GET /api/users/{id}/` - получение конкретного пользователя
- `PUT /api/users/{id}/` - обновление пользователя
- `DELETE /api/users/{id}/` - удаление пользователя

**Дополнительные эндпоинты:**
- `GET /api/users/me/` - информация о текущем пользователе

**Фильтрация:**
- `?search=username` - поиск по имени пользователя и email
- `?ordering=-date_joined` - сортировка

## Аутентификация

API поддерживает следующие типы аутентификации:
- Session Authentication (для веб-интерфейса)
- Basic Authentication

## Разрешения

- **Чтение**: доступно всем пользователям
- **Создание/Обновление/Удаление**: только аутентифицированным пользователям
- **Пользователи**: только аутентифицированным пользователям

## Пагинация

API использует пагинацию по страницам с размером страницы 20 элементов.

## JavaScript клиент

Создан JavaScript клиент для работы с API (`static/js/api-client.js`):

```javascript
// Примеры использования
const apiClient = new ApiClient();

// Получить предстоящие события
const events = await apiClient.getUpcomingEvents();

// Создать новое событие
const newEvent = await apiClient.createEvent({
    name: 'Новый концерт',
    category: 'концерт',
    date: '2024-01-15',
    time: '19:00',
    price: '1000 руб',
    description: 'Описание концерта'
});

// Получить последние новости
const news = await apiClient.getRecentNews(5);
```

## Демо страница

Создана демонстрационная страница для тестирования API:
- URL: `/api-demo/`
- Включает интерактивные примеры работы с API
- Показывает фильтрацию, поиск и создание объектов

## Настройки

Настройки DRF находятся в `settings.py`:

```python
REST_FRAMEWORK = {
    'DEFAULT_PERMISSION_CLASSES': [
        'rest_framework.permissions.IsAuthenticatedOrReadOnly',
    ],
    'DEFAULT_AUTHENTICATION_CLASSES': [
        'rest_framework.authentication.SessionAuthentication',
        'rest_framework.authentication.BasicAuthentication',
    ],
    'DEFAULT_PAGINATION_CLASS': 'rest_framework.pagination.PageNumberPagination',
    'PAGE_SIZE': 20,
    'DEFAULT_FILTER_BACKENDS': [
        'django_filters.rest_framework.DjangoFilterBackend',
        'rest_framework.filters.SearchFilter',
        'rest_framework.filters.OrderingFilter',
    ],
}
```

## Примеры запросов

### Получить все события
```bash
curl -X GET http://localhost:8000/api/events/
```

### Создать новое событие
```bash
curl -X POST http://localhost:8000/api/events/ \
  -H "Content-Type: application/json" \
  -H "X-CSRFToken: your-csrf-token" \
  -d '{
    "name": "Концерт классической музыки",
    "category": "концерт",
    "date": "2024-01-20",
    "time": "19:00",
    "price": "1500 руб",
    "description": "Вечер классической музыки"
  }'
```

### Получить предстоящие события
```bash
curl -X GET http://localhost:8000/api/events/upcoming/
```

### Фильтрация событий
```bash
curl -X GET "http://localhost:8000/api/events/?category=концерт&date=2024-01-20"
```

## Автоматическая очистка файлов

Благодаря `django-cleanup`, при удалении объектов с изображениями, файлы автоматически удаляются с сервера.
