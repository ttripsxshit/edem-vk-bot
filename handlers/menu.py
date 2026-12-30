from vkbottle.bot import Bot, Message

from data.demo_texts import DEMO_NOTICE, SECTION_TEXTS, WELCOME_TEXT
from handlers.location import send_location
from handlers.services import find_category, find_service, show_category, show_service
from keyboards.main import get_main_keyboard
from keyboards.services import get_services_keyboard


def normalize_text(message: Message) -> str:
    return (message.text or "").strip().lower()


async def send_section(message: Message, section: str) -> None:
    section_text = SECTION_TEXTS.get(section)
    if section_text is None:
        await message.answer(
            "Раздел временно недоступен.",
            keyboard=get_main_keyboard(),
        )
        return

    if section in ("services", "booking"):
        section_text += f"\n\n━━━━━━━━━━━━━━━━━━\n\n{DEMO_NOTICE}"

    keyboard = get_services_keyboard() if section == "services" else get_main_keyboard()
    await message.answer(section_text, keyboard=keyboard)


async def handle_menu_message(message: Message) -> None:
    text = normalize_text(message)

    if text in ("⬅️ главное меню", "главное меню"):
        await message.answer(WELCOME_TEXT, keyboard=get_main_keyboard())
        return

    if text in ("⬅️ к категориям", "к категориям"):
        await send_section(message, "services")
        return

    if "как нас найти" in text:
        await send_location(message)
        return

    category = find_category(text)
    if category:
        await show_category(message, category)
        return

    service_name = find_service(text)
    if service_name:
        await show_service(message, service_name)
        return

    if "записаться" in text:
        await send_section(message, "booking")
    elif "услуги" in text:
        await send_section(message, "services")
    elif "мои записи" in text:
        await send_section(message, "my_bookings")
    elif "о студии" in text:
        await send_section(message, "about")
    elif "связаться" in text:
        await send_section(message, "contact")
    else:
        await message.answer(
            "Не совсем понял ваш запрос.\n\n"
            "Пожалуйста, воспользуйтесь кнопками меню.",
            keyboard=get_main_keyboard(),
        )


def register_menu_handlers(bot: Bot) -> None:
    @bot.on.message()
    async def handle_message(message: Message):
        await handle_menu_message(message)
