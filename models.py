from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton
import asyncio
import aiosqlite
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command

dp = Dispatcher()

# 1. Сначала создаем клавиатуру (ВНЕ функции)
admin_menu = InlineKeyboardMarkup(inline_keyboard=[
    [
        InlineKeyboardButton(text="➕ Добавить", callback_data="add"),
        InlineKeyboardButton(text="📝 Изменить", callback_data="edit")
    ],
    [
        InlineKeyboardButton(text="🔎 Поиск", callback_data="search"),
        InlineKeyboardButton(text="📋 Список всех", callback_data="list_all")
    ],
    [
        InlineKeyboardButton(text="📚 Записать на курс", callback_data="enroll"),
        InlineKeyboardButton(text="📊 Отчет", callback_data="report")
    ],
    [
        InlineKeyboardButton(text="❌ Удалить", callback_data="delete"),
        InlineKeyboardButton(text="🚪 Выход", callback_data="exit")
    ]
])

# 2. Твоя функция проверки (Обработчик)
# Мы передаем сюда 'message', чтобы бот знал, кому отвечать
@dp.message()
async def check_admin_access(message: types.Message):
    user_id = message.from_user.id
    ADMIN_ID = 8616078594  # Твой ID

    if user_id == ADMIN_ID:
        # Отправляем гифку
        await message.answer_animation(
            animation="https://media3.giphy.com/media/v1.Y2lkPTc5MGI3NjExZ2dtaTEyMHpjeDE2dnllcDlzNWlqdTRibDZ3dGMxNDRtanl5M3owaCZlcD12MV9pbnRlcm5hbF9naWZfYnlfaWQmY3Q9Zw/EeTdz8uZ0nLuvCOffN/giphy.gif",
            caption="Привет, Админ! Доступ разрешен. 👑"
        )
        # Отправляем меню КНОПКАМИ
        await message.answer(
            text="Выберите действие из панели управления:",
            reply_markup=admin_menu
        )
    else:
        await message.answer("Доступ отклонен. Вы не являетесь администратором.")
