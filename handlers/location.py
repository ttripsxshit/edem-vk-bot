from vkbottle.bot import Message

from keyboards.main import get_main_keyboard


LOCATION_MAIN = "photo-243018616_456239021"
LOCATION_ENTRANCE = "photo-243018616_456239022"

YANDEX_MAPS_URL = (
    "https://yandex.ru/maps/?text="
    "%D0%9A%D1%83%D0%B7%D0%BD%D0%B5%D1%86%D0%BA"
    "%2C%20%D1%83%D0%BB%D0%B8%D1%86%D0%B0"
    "%20%D0%9A%D0%B0%D0%BB%D0%B8%D0%BD%D0%B8%D0%BD%D0%B0"
    "%2C%20197"
)


async def send_location(message: Message) -> None:
    await message.answer(
        "📍 КАК НАС НАЙТИ\n\n"
        "Студия красоты и здоровья «ЭДЕМ»\n\n"
        "📌 Адрес:\n"
        "г. Кузнецк, ул. Калинина, 197\n\n"
        "🏢 Второй этаж, направо.\n\n"
        "Вход в студию обозначен жёлтыми баннерами.\n"
        "Посмотрите на фотографии, чтобы легко найти нужную дверь.\n\n"
        f"🗺 Яндекс Карты:\n{YANDEX_MAPS_URL}",
        attachment=LOCATION_MAIN,
    )

    await message.answer(
        "🚪 КАК ПРОЙТИ В СТУДИЮ\n\n"
        "1. Найдите жёлтую дверь с баннерами.\n"
        "2. Поднимитесь на второй этаж.\n"
        "3. На втором этаже поверните направо.\n\n"
        "Будем рады видеть вас в студии «ЭДЕМ»!",
        attachment=LOCATION_ENTRANCE,
        keyboard=get_main_keyboard(),
    )
