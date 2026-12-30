from vkbottle.bot import Message

from data.demo_data import DEMO_SERVICES
from keyboards.services import (
    get_category_keyboard,
    get_service_keyboard,
    get_services_keyboard,
)


def find_category(normalized_text: str) -> str | None:
    for category in DEMO_SERVICES:
        if normalized_text in (f"📂 {category}".lower(), category.lower()):
            return category
    return None


def find_service(normalized_text: str) -> str | None:
    for services in DEMO_SERVICES.values():
        for service in services:
            service_name = service["name"]
            if normalized_text in (f"💆 {service_name}".lower(), service_name.lower()):
                return service_name
    return None


async def show_category(message: Message, category: str) -> None:
    services = DEMO_SERVICES.get(category)
    if not services:
        await message.answer(
            "Категория не найдена.",
            keyboard=get_services_keyboard(),
        )
        return

    await message.answer(
        f"📂 {category.upper()}\n\n"
        "Выберите интересующую процедуру:",
        keyboard=get_category_keyboard(category),
    )


async def show_service(message: Message, service_name: str) -> None:
    for services in DEMO_SERVICES.values():
        for service in services:
            if service["name"].lower() == service_name.lower():
                response = (
                    f"✨ {service['name']}\n\n"
                    f"{service['description']}\n\n"
                    f"💰 Стоимость: {service['price']} ₽\n"
                    f"⏱ Продолжительность: {service['duration']} минут"
                )
                await message.answer(response, keyboard=get_service_keyboard())
                return

    await message.answer(
        "Не удалось найти эту процедуру.",
        keyboard=get_services_keyboard(),
    )
