from aiogram.utils.keyboard import InlineKeyboardBuilder
from aiogram.filters.callback_data import CallbackData
from aiogram.types import InlineKeyboardButton
from aiogram.utils.keyboard import InlineKeyboardBuilder


class FilmCallback(CallbackData, prefix="films", sep=","):
    id: int
    name: str


def films_keyboard_markup(films_list: list[dict], offset: int | None = None, skip: int | None = None):
    """
    Створює клавіатуру на основі отриманого списку фільмів
    Приклад використання
    >>> await message.answer(
            text="Some text",
            reply_markup=films_keyboard_markup(films_list)
        )
    """

    # Створюємо та налаштовуємо клавіатуру
    builder = InlineKeyboardBuilder()

    for index, film_data in enumerate(films_list):
        info_cb = FilmCallback(id=index, **film_data)
        builder.row(
            InlineKeyboardButton(
                text=info_cb.name,
                callback_data=info_cb.pack()
            ))

    return builder.as_markup()
