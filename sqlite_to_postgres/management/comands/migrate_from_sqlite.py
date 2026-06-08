from django.core.management.base import BaseCommand
from sqlite_to_postgres.data_loader import migrate_all
import logging

logger = logging.getLogger(__name__)


class Command(BaseCommand):
    help = 'Перенос данных из SQLite в PostgreSQL'

    def handle(self, *args, **options):        
        self.stdout.write(self.style.NOTICE('🚀 Запуск миграции из SQLite в PostgreSQL...'))
        
        try:
            migrate_all()
            self.stdout.write(self.style.SUCCESS('✅ Миграция успешно завершена!'))
            
        except Exception as e:
            logger.exception("Критическая ошибка при миграции")
            self.stdout.write(self.style.ERROR(f'❌ Ошибка: {e}'))