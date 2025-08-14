from django.core.management.base import BaseCommand
import os
import shutil
from django.conf import settings

class Command(BaseCommand):
    help = 'Перемещает медиа-файлы из корня проекта в папку media'

    def handle(self, *args, **options):
        # Пути к папкам
        old_events_dir = os.path.join(settings.BASE_DIR, 'events')
        new_events_dir = os.path.join(settings.MEDIA_ROOT, 'events')
        
        # Создаем папку media/events, если её нет
        if not os.path.exists(new_events_dir):
            os.makedirs(new_events_dir)
            self.stdout.write(f'Создана папка: {new_events_dir}')
        
        # Перемещаем файлы из events/ в media/events/
        if os.path.exists(old_events_dir):
            moved_count = 0
            for filename in os.listdir(old_events_dir):
                old_path = os.path.join(old_events_dir, filename)
                new_path = os.path.join(new_events_dir, filename)
                
                if os.path.isfile(old_path):
                    try:
                        shutil.move(old_path, new_path)
                        moved_count += 1
                        self.stdout.write(f'Перемещен файл: {filename}')
                    except Exception as e:
                        self.stdout.write(self.style.ERROR(f'Ошибка при перемещении {filename}: {e}'))
            
            # Удаляем старую папку events, если она пуста
            if os.path.exists(old_events_dir) and not os.listdir(old_events_dir):
                os.rmdir(old_events_dir)
                self.stdout.write(f'Удалена пустая папка: {old_events_dir}')
            
            self.stdout.write(
                self.style.SUCCESS(f'Успешно перемещено {moved_count} файлов')
            )
        else:
            self.stdout.write('Папка events/ не найдена в корне проекта')
        
        # Проверяем, есть ли другие медиа-файлы в корне
        root_files = []
        for item in os.listdir(settings.BASE_DIR):
            item_path = os.path.join(settings.BASE_DIR, item)
            if os.path.isfile(item_path) and item.lower().endswith(('.jpg', '.jpeg', '.png', '.gif', '.bmp')):
                root_files.append(item)
        
        if root_files:
            self.stdout.write(self.style.WARNING(f'Найдены изображения в корне проекта: {root_files}'))
            self.stdout.write('Рекомендуется переместить их в папку media/')

