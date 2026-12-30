import os

from dotenv import load_dotenv

load_dotenv()

VK_TOKEN = os.getenv("VK_TOKEN")
ADMIN_ID_RAW = os.getenv("ADMIN_ID")

if not VK_TOKEN:
    raise ValueError("VK_TOKEN не найден в .env")

# В демонстрационном режиме ADMIN_ID не используется.
# Оставляем параметр необязательным для будущего подключения уведомлений.
ADMIN_ID = None
if ADMIN_ID_RAW:
    try:
        ADMIN_ID = int(ADMIN_ID_RAW)
    except ValueError as exc:
        raise ValueError("ADMIN_ID должен быть числовым ID сообщества или пользователя VK") from exc
