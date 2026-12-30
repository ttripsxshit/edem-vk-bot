from vkbottle.bot import Bot, Message

from data.demo_texts import WELCOME_TEXT
from keyboards.main import get_main_keyboard


START_COMMANDS = ["начать", "старт", "привет", "/start"]


def register_start_handlers(bot: Bot) -> None:
    @bot.on.message(text=START_COMMANDS)
    async def handle_start(message: Message):
        await message.answer(
            WELCOME_TEXT,
            keyboard=get_main_keyboard(),
        )
