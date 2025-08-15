#!/usr/bin/env python
"""
Простой тест для проверки API функциональности
"""
import os
import sys
import django
from django.test import TestCase
from django.contrib.auth import get_user_model
from rest_framework.test import APIClient
from rest_framework import status
from rest_framework.authtoken.models import Token
from postapp.models import Event, News, Venue, Ensemble
from datetime import date, time

# Настройка Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'blog.settings')
django.setup()

User = get_user_model()

def test_api_functionality():
    """Тест основной функциональности API"""
    print("🧪 Начинаем тестирование API...")
    
    # Создаем тестового пользователя
    user = User.objects.create_user(
        username='testuser',
        email='test@example.com',
        password='testpass123'
    )
    print(f"✅ Создан тестовый пользователь: {user.username}")
    
    # Создаем токен
    token = Token.objects.create(user=user)
    print(f"✅ Создан токен: {token.key[:10]}...")
    
    # Создаем тестовые данные
    venue = Venue.objects.create(
        name='Тестовая площадка',
        address='Тестовый адрес',
        description='Тестовое описание'
    )
    print(f"✅ Создана площадка: {venue.name}")
    
    ensemble = Ensemble.objects.create(
        name='Тестовый коллектив',
        description='Тестовое описание'
    )
    print(f"✅ Создан коллектив: {ensemble.name}")
    
    # Создаем событие
    event = Event.objects.create(
        name='Тестовое событие',
        description='Тестовое описание',
        date=date(2024, 12, 25),
        time=time(18, 0),
        venue=venue,
        created_by=user
    )
    print(f"✅ Создано событие: {event.name}")
    
    # Создаем новость
    news = News.objects.create(
        title='Тестовая новость',
        content='Тестовое содержание',
        excerpt='Тестовое краткое описание',
        author=user,
        is_published=True
    )
    print(f"✅ Создана новость: {news.title}")
    
    # Тестируем API
    client = APIClient()
    
    # Тест 1: Получение списка событий без авторизации (должно работать)
    print("\n📋 Тест 1: Получение списка событий без авторизации")
    try:
        response = client.get('/api/events/')
        if response.status_code == 200:
            print("✅ Успешно получен список событий")
        else:
            print(f"❌ Ошибка: {response.status_code}")
    except Exception as e:
        print(f"❌ Исключение: {e}")
    
    # Тест 2: Создание события без авторизации (должно быть запрещено)
    print("\n📋 Тест 2: Создание события без авторизации")
    try:
        data = {
            'name': 'Новое событие',
            'description': 'Описание',
            'date': '2024-12-26',
            'time': '19:00:00',
            'venue': venue.id
        }
        response = client.post('/api/events/', data)
        if response.status_code == 401:
            print("✅ Правильно запрещено создание без авторизации")
        else:
            print(f"❌ Неожиданный статус: {response.status_code}")
    except Exception as e:
        print(f"❌ Исключение: {e}")
    
    # Тест 3: Создание события с авторизацией
    print("\n📋 Тест 3: Создание события с авторизацией")
    try:
        client.credentials(HTTP_AUTHORIZATION=f'Token {token.key}')
        data = {
            'name': 'Авторизованное событие',
            'description': 'Описание',
            'date': '2024-12-27',
            'time': '20:00:00',
            'venue': venue.id
        }
        response = client.post('/api/events/', data)
        if response.status_code == 201:
            print("✅ Успешно создано событие с авторизацией")
        else:
            print(f"❌ Ошибка: {response.status_code}")
    except Exception as e:
        print(f"❌ Исключение: {e}")
    
    # Тест 4: Получение списка новостей
    print("\n📋 Тест 4: Получение списка новостей")
    try:
        response = client.get('/api/news/')
        if response.status_code == 200:
            print("✅ Успешно получен список новостей")
        else:
            print(f"❌ Ошибка: {response.status_code}")
    except Exception as e:
        print(f"❌ Исключение: {e}")
    
    # Тест 5: Получение информации о пользователе
    print("\n📋 Тест 5: Получение информации о пользователе")
    try:
        response = client.get('/api/users/me/')
        if response.status_code == 200:
            print("✅ Успешно получена информация о пользователе")
        else:
            print(f"❌ Ошибка: {response.status_code}")
    except Exception as e:
        print(f"❌ Исключение: {e}")
    
    # Тест 6: Получение токена через API
    print("\n📋 Тест 6: Получение токена через API")
    try:
        client.credentials()  # Сбрасываем авторизацию
        data = {
            'username': 'testuser',
            'password': 'testpass123'
        }
        response = client.post('/api/tokens/login/', data)
        if response.status_code == 200:
            print("✅ Успешно получен токен через API")
        else:
            print(f"❌ Ошибка: {response.status_code}")
    except Exception as e:
        print(f"❌ Исключение: {e}")
    
    print("\n🎉 Тестирование завершено!")
    
    # Очистка
    Token.objects.all().delete()
    Event.objects.all().delete()
    News.objects.all().delete()
    Venue.objects.all().delete()
    Ensemble.objects.all().delete()
    User.objects.all().delete()
    print("🧹 Тестовые данные очищены")

if __name__ == '__main__':
    test_api_functionality()
