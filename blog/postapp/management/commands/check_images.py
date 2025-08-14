from django.core.management.base import BaseCommand
from postapp.models import Event, News
import os
from django.conf import settings

class Command(BaseCommand):
    help = 'Проверяет состояние изображений в базе данных и файловой системе'

    def handle(self, *args, **options):
        self.stdout.write('=== ДИАГНОСТИКА ИЗОБРАЖЕНИЙ ===\n')
        
        # Проверяем события
        self.stdout.write('СОБЫТИЯ:')
        events = Event.objects.all()
        events_with_images = 0
        events_with_valid_images = 0
        
        for event in events:
            if event.image:
                events_with_images += 1
                image_path = os.path.join(settings.MEDIA_ROOT, event.image.name)
                
                if os.path.exists(image_path):
                    events_with_valid_images += 1
                    self.stdout.write(f'  ✅ {event.name}: {event.image.name}')
                else:
                    self.stdout.write(f'  ❌ {event.name}: {event.image.name} (файл не найден)')
            else:
                self.stdout.write(f'  ⚪ {event.name}: без изображения')
        
        self.stdout.write(f'\nСобытий с изображениями: {events_with_images}/{events.count()}')
        self.stdout.write(f'Событий с валидными изображениями: {events_with_valid_images}/{events_with_images}')
        
        # Проверяем новости
        self.stdout.write('\nНОВОСТИ:')
        news = News.objects.all()
        news_with_images = 0
        news_with_valid_images = 0
        
        for item in news:
            if item.image:
                news_with_images += 1
                image_path = os.path.join(settings.MEDIA_ROOT, item.image.name)
                
                if os.path.exists(image_path):
                    news_with_valid_images += 1
                    self.stdout.write(f'  ✅ {item.title}: {item.image.name}')
                else:
                    self.stdout.write(f'  ❌ {item.title}: {item.image.name} (файл не найден)')
            else:
                self.stdout.write(f'  ⚪ {item.title}: без изображения')
        
        self.stdout.write(f'\nНовостей с изображениями: {news_with_images}/{news.count()}')
        self.stdout.write(f'Новостей с валидными изображениями: {news_with_valid_images}/{news_with_images}')
        
        # Проверяем папки
        self.stdout.write('\nПАПКИ:')
        media_root = settings.MEDIA_ROOT
        events_dir = os.path.join(media_root, 'events')
        news_dir = os.path.join(media_root, 'news')
        
        self.stdout.write(f'MEDIA_ROOT: {media_root} {"✅" if os.path.exists(media_root) else "❌"}')
        self.stdout.write(f'events/: {events_dir} {"✅" if os.path.exists(events_dir) else "❌"}')
        self.stdout.write(f'news/: {news_dir} {"✅" if os.path.exists(news_dir) else "❌"}')
        
        # Проверяем файлы в папках
        if os.path.exists(events_dir):
            files = os.listdir(events_dir)
            self.stdout.write(f'Файлов в events/: {len(files)}')
            if files:
                self.stdout.write(f'Примеры: {files[:5]}')
        
        if os.path.exists(news_dir):
            files = os.listdir(news_dir)
            self.stdout.write(f'Файлов в news/: {len(files)}')
            if files:
                self.stdout.write(f'Примеры: {files[:5]}')
        
        # Проверяем старые папки
        old_events_dir = os.path.join(settings.BASE_DIR, 'events')
        if os.path.exists(old_events_dir):
            files = os.listdir(old_events_dir)
            self.stdout.write(f'\n⚠️  Найдена старая папка events/ в корне: {len(files)} файлов')
            self.stdout.write('Рекомендуется выполнить: python manage.py move_media_files')
        
        self.stdout.write('\n=== КОНЕЦ ДИАГНОСТИКИ ===')

