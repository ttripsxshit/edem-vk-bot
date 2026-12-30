import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DATABASE_PATH = BASE_DIR / "data" / "edem.sqlite3"


def get_connection() -> sqlite3.Connection:
    """Создаёт соединение с локальной SQLite-базой."""
    DATABASE_PATH.parent.mkdir(parents=True, exist_ok=True)

    connection = sqlite3.connect(DATABASE_PATH)
    connection.row_factory = sqlite3.Row
    return connection


def init_db() -> None:
    """
    Подготавливает структуру базы для будущих заявок.

    В демонстрационном режиме записи не создаются и не сохраняются.
    """
    connection = get_connection()
    try:
        with connection:
            connection.execute(
                """
                CREATE TABLE IF NOT EXISTS bookings (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    vk_user_id INTEGER NOT NULL,
                    service_name TEXT NOT NULL,
                    specialist_name TEXT,
                    visit_date TEXT,
                    visit_time TEXT,
                    customer_name TEXT,
                    phone TEXT,
                    status TEXT NOT NULL DEFAULT 'new',
                    created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
                )
                """
            )
            connection.execute(
                """
                CREATE INDEX IF NOT EXISTS idx_bookings_vk_user_id
                ON bookings (vk_user_id)
                """
            )
    finally:
        connection.close()
