from django.core.management.base import BaseCommand
from django.core.cache import cache

class Command(BaseCommand):
    help = 'Очищает кеш статистики сайта'

    def handle(self, *args, **options):
        # Очищаем кеш статистики
        cache.delete('site_stats')
        cache.delete('navigation_data')
        cache.delete('latest_events')
        cache.delete('upcoming_events')
        cache.delete('latest_news')
        cache.delete('news_list')
        cache.delete('venues_list')
        cache.delete('ensembles_list')
        
        self.stdout.write(
            self.style.SUCCESS('Кеш статистики сайта успешно очищен')
        )

