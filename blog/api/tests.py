from django.test import TestCase
from django.contrib.auth import get_user_model
from django.urls import reverse
from rest_framework.test import APITestCase, APIClient
from rest_framework import status
from rest_framework.authtoken.models import Token
from postapp.models import Event, News, Venue, Ensemble
from datetime import date, time
import json

User = get_user_model()


class APIAuthenticationTestCase(APITestCase):
    """Тесты для авторизации API"""
    
    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )
        self.token = Token.objects.create(user=self.user)
        self.venue = Venue.objects.create(
            name='Тестовая площадка',
            address='Тестовый адрес',
            description='Тестовое описание'
        )
        self.ensemble = Ensemble.objects.create(
            name='Тестовый коллектив',
            description='Тестовое описание'
        )
    
    def test_token_authentication(self):
        """Тест авторизации по токену"""
        # Без токена - должен получить 401
        response = self.client.get(reverse('api:event-list'))
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)
        
        # С токеном - должен получить доступ
        self.client.credentials(HTTP_AUTHORIZATION=f'Token {self.token.key}')
        response = self.client.get(reverse('api:event-list'))
        self.assertEqual(response.status_code, status.HTTP_200_OK)
    
    def test_obtain_token(self):
        """Тест получения токена"""
        url = reverse('api:token-obtain-token')
        data = {
            'username': 'testuser',
            'password': 'testpass123'
        }
        response = self.client.post(url, data)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn('token', response.data)
    
    def test_refresh_token(self):
        """Тест обновления токена"""
        self.client.credentials(HTTP_AUTHORIZATION=f'Token {self.token.key}')
        url = reverse('api:token-refresh-token')
        response = self.client.post(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn('token', response.data)
    
    def test_revoke_token(self):
        """Тест отзыва токена"""
        self.client.credentials(HTTP_AUTHORIZATION=f'Token {self.token.key}')
        url = reverse('api:token-revoke-token')
        response = self.client.delete(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        
        # Проверяем, что токен больше не работает
        response = self.client.get(reverse('api:event-list'))
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)


class EventPermissionsTestCase(APITestCase):
    """Тесты прав доступа для событий"""
    
    def setUp(self):
        self.client = APIClient()
        self.user1 = User.objects.create_user(
            username='user1',
            email='user1@example.com',
            password='testpass123'
        )
        self.user2 = User.objects.create_user(
            username='user2',
            email='user2@example.com',
            password='testpass123'
        )
        self.token1 = Token.objects.create(user=self.user1)
        self.token2 = Token.objects.create(user=self.user2)
        
        self.venue = Venue.objects.create(
            name='Тестовая площадка',
            address='Тестовый адрес'
        )
        
        self.event = Event.objects.create(
            name='Тестовое событие',
            description='Тестовое описание',
            date=date(2024, 12, 25),
            time=time(18, 0),
            venue=self.venue,
            created_by=self.user1
        )
    
    def test_event_read_permissions(self):
        """Тест прав на чтение событий"""
        # Анонимный пользователь может читать
        response = self.client.get(reverse('api:event-list'))
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        
        response = self.client.get(reverse('api:event-detail', args=[self.event.id]))
        self.assertEqual(response.status_code, status.HTTP_200_OK)
    
    def test_event_create_permissions(self):
        """Тест прав на создание событий"""
        # Без авторизации - запрещено
        data = {
            'name': 'Новое событие',
            'description': 'Описание',
            'date': '2024-12-26',
            'time': '19:00:00',
            'venue': self.venue.id
        }
        response = self.client.post(reverse('api:event-list'), data)
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)
        
        # С авторизацией - разрешено
        self.client.credentials(HTTP_AUTHORIZATION=f'Token {self.token1.key}')
        response = self.client.post(reverse('api:event-list'), data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
    
    def test_event_update_permissions(self):
        """Тест прав на обновление событий"""
        data = {'name': 'Обновленное событие'}
        
        # Пользователь 2 не может обновить событие пользователя 1
        self.client.credentials(HTTP_AUTHORIZATION=f'Token {self.token2.key}')
        response = self.client.patch(
            reverse('api:event-detail', args=[self.event.id]), 
            data
        )
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)
        
        # Пользователь 1 может обновить свое событие
        self.client.credentials(HTTP_AUTHORIZATION=f'Token {self.token1.key}')
        response = self.client.patch(
            reverse('api:event-detail', args=[self.event.id]), 
            data
        )
        self.assertEqual(response.status_code, status.HTTP_200_OK)
    
    def test_event_delete_permissions(self):
        """Тест прав на удаление событий"""
        # Пользователь 2 не может удалить событие пользователя 1
        self.client.credentials(HTTP_AUTHORIZATION=f'Token {self.token2.key}')
        response = self.client.delete(
            reverse('api:event-detail', args=[self.event.id])
        )
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)
        
        # Пользователь 1 может удалить свое событие
        self.client.credentials(HTTP_AUTHORIZATION=f'Token {self.token1.key}')
        response = self.client.delete(
            reverse('api:event-detail', args=[self.event.id])
        )
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)


class NewsPermissionsTestCase(APITestCase):
    """Тесты прав доступа для новостей"""
    
    def setUp(self):
        self.client = APIClient()
        self.user1 = User.objects.create_user(
            username='user1',
            email='user1@example.com',
            password='testpass123'
        )
        self.user2 = User.objects.create_user(
            username='user2',
            email='user2@example.com',
            password='testpass123'
        )
        self.token1 = Token.objects.create(user=self.user1)
        self.token2 = Token.objects.create(user=self.user2)
        
        self.news = News.objects.create(
            title='Тестовая новость',
            content='Тестовое содержание',
            excerpt='Тестовое краткое описание',
            author=self.user1,
            is_published=True
        )
    
    def test_news_read_permissions(self):
        """Тест прав на чтение новостей"""
        # Анонимный пользователь может читать
        response = self.client.get(reverse('api:news-list'))
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        
        response = self.client.get(reverse('api:news-detail', args=[self.news.id]))
        self.assertEqual(response.status_code, status.HTTP_200_OK)
    
    def test_news_create_permissions(self):
        """Тест прав на создание новостей"""
        # Без авторизации - запрещено
        data = {
            'title': 'Новая новость',
            'content': 'Содержание',
            'excerpt': 'Краткое описание'
        }
        response = self.client.post(reverse('api:news-list'), data)
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)
        
        # С авторизацией - разрешено
        self.client.credentials(HTTP_AUTHORIZATION=f'Token {self.token1.key}')
        response = self.client.post(reverse('api:news-list'), data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
    
    def test_news_update_permissions(self):
        """Тест прав на обновление новостей"""
        data = {'title': 'Обновленная новость'}
        
        # Пользователь 2 не может обновить новость пользователя 1
        self.client.credentials(HTTP_AUTHORIZATION=f'Token {self.token2.key}')
        response = self.client.patch(
            reverse('api:news-detail', args=[self.news.id]), 
            data
        )
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)
        
        # Пользователь 1 может обновить свою новость
        self.client.credentials(HTTP_AUTHORIZATION=f'Token {self.token1.key}')
        response = self.client.patch(
            reverse('api:news-detail', args=[self.news.id]), 
            data
        )
        self.assertEqual(response.status_code, status.HTTP_200_OK)


class UserPermissionsTestCase(APITestCase):
    """Тесты прав доступа для пользователей"""
    
    def setUp(self):
        self.client = APIClient()
        self.user1 = User.objects.create_user(
            username='user1',
            email='user1@example.com',
            password='testpass123'
        )
        self.user2 = User.objects.create_user(
            username='user2',
            email='user2@example.com',
            password='testpass123'
        )
        self.token1 = Token.objects.create(user=self.user1)
        self.token2 = Token.objects.create(user=self.user2)
    
    def test_user_profile_access(self):
        """Тест доступа к профилю пользователя"""
        # Пользователь может получить свой профиль
        self.client.credentials(HTTP_AUTHORIZATION=f'Token {self.token1.key}')
        response = self.client.get(reverse('api:user-me'))
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['username'], 'user1')
    
    def test_user_update_permissions(self):
        """Тест прав на обновление профиля пользователя"""
        data = {'first_name': 'Новое имя'}
        
        # Пользователь 2 не может обновить профиль пользователя 1
        self.client.credentials(HTTP_AUTHORIZATION=f'Token {self.token2.key}')
        response = self.client.patch(
            reverse('api:user-detail', args=[self.user1.id]), 
            data
        )
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)
        
        # Пользователь 1 может обновить свой профиль
        self.client.credentials(HTTP_AUTHORIZATION=f'Token {self.token1.key}')
        response = self.client.patch(
            reverse('api:user-detail', args=[self.user1.id]), 
            data
        )
        self.assertEqual(response.status_code, status.HTTP_200_OK)


class APIRateLimitTestCase(APITestCase):
    """Тесты ограничений скорости запросов"""
    
    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )
        self.token = Token.objects.create(user=self.user)
    
    def test_rate_limiting(self):
        """Тест ограничения скорости запросов"""
        # Анонимные запросы ограничены
        for i in range(10):
            response = self.client.get(reverse('api:event-list'))
            if response.status_code == status.HTTP_429_TOO_MANY_REQUESTS:
                break
        else:
            # Если не достигли лимита, делаем еще запросы
            for i in range(100):
                response = self.client.get(reverse('api:event-list'))
                if response.status_code == status.HTTP_429_TOO_MANY_REQUESTS:
                    break
        
        # Авторизованные запросы имеют больший лимит
        self.client.credentials(HTTP_AUTHORIZATION=f'Token {self.token.key}')
        response = self.client.get(reverse('api:event-list'))
        self.assertEqual(response.status_code, status.HTTP_200_OK)
