import logging
from .models import Genre, Person, FilmWork, GenreFilmWork, PersonFilmWork
from .db import get_sqlite_connection, get_postgres_connection

BATCH_SIZE = 100
logger = logging.getLogger(__name__)


def load_data(table_name: str, model_class, column_names: list):
    logger.info(f"🚀 Начинаем загрузку таблицы: {table_name}")

    with get_sqlite_connection() as sqlite_conn, get_postgres_connection() as pg_conn:
        sqlite_cur = sqlite_conn.cursor()
        
        columns_str = ", ".join(column_names)
        sqlite_cur.execute(f"SELECT {columns_str} FROM {table_name}")
        
        pg_cur = pg_conn.cursor()
        loaded_count = 0

        while batch := sqlite_cur.fetchmany(BATCH_SIZE):
            for row in batch:
                try:
                    data_dict = dict(row)
                    obj = model_class(**data_dict)

                    values = [getattr(obj, col) for col in column_names]

                    placeholders = ", ".join(["%s"] * len(column_names))
                    query = f"""
                        INSERT INTO content.{table_name} ({columns_str})
                        VALUES ({placeholders})
                        ON CONFLICT (id) DO NOTHING
                    """
                    
                    pg_cur.execute(query, values)
                    loaded_count += 1

                except Exception as e:
                    logger.error(f"Ошибка в таблице {table_name}, запись {data_dict.get('id')}: {e}")

            pg_conn.commit()

    logger.info(f"✅ Таблица {table_name} загружена. Записей: {loaded_count}")


def migrate_all():
    logger.info("=== Начало полной миграции из SQLite в PostgreSQL ===")

    load_data("genre", Genre, ["id", "name", "description", "created", "modified"])
    load_data("person", Person, ["id", "full_name", "created", "modified"])
    load_data("film_work", FilmWork, ["id", "title", "description", "creation_date", 
                                      "rating", "type", "created", "modified"])
    
    load_data("genre_film_work", GenreFilmWork, ["id", "genre_id", "film_work_id", "created", "modified"])
    load_data("person_film_work", PersonFilmWork, ["id", "person_id", "film_work_id", "role", "created", "modified"])

    logger.info("=== Миграция успешно завершена! ===")