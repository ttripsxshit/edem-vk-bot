from vkbottle.bot import Bot

from config import VK_TOKEN
from database import init_db
from handlers.menu import register_menu_handlers
from handlers.start import register_start_handlers


def create_bot() -> Bot:
    bot = Bot(token=VK_TOKEN)

    # Сначала регистрируем точечные команды, затем общий обработчик меню.
    register_start_handlers(bot)
    register_menu_handlers(bot)

    return bot


def main() -> None:
    init_db()
    bot = create_bot()
    print("EDEM VK DEMO запущен!")
    bot.run()


if __name__ == "__main__":
    main()
