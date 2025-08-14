from django.core.management.base import BaseCommand
from postapp.models import Event, News
import os

class Command(BaseCommand):
    help = 'Исправляет пути к изображениям в базе данных'

    def handle(self, *args, **options):
        # Исправляем пути для событий
        events_fixed = 0
        for event in Event.objects.all():
            if event.image and event.image.name:
                # Проверяем, существует ли файл по старому пути
                old_path = os.path.join('events', os.path.basename(event.image.name))
                new_path = os.path.join('media', 'events', os.path.basename(event.image.name))
                
                if os.path.exists(old_path):
                    # Если файл существует в старой папке, обновляем путь
                    event.image.name = f'events/{os.path.basename(event.image.name)}'
                    event.save()
                    events_fixed += 1
                    self.stdout.write(f'Исправлен путь для события: {event.name}')
        
        # Исправляем пути для новостей
        news_fixed = 0
        for news in News.objects.all():
            if news.image and news.image.name:
                # Проверяем, существует ли файл по старому пути
                old_path = os.path.join('news', os.path.basename(news.image.name))
                new_path = os.path.join('media', 'news', os.path.basename(news.image.name))
                
                if os.path.exists(old_path):
                    # Если файл существует в старой папке, обновляем путь
                    news.image.name = f'news/{os.path.basename(news.image.name)}'
                    news.save()
                    news_fixed += 1
                    self.stdout.write(f'Исправлен путь для новости: {news.title}')
        
        self.stdout.write(
            self.style.SUCCESS(f'Исправлено путей: {events_fixed} событий, {news_fixed} новостей')
        )

