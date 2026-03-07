import asyncio
import logging
import translators as ts
from aiogram import Bot, Dispatcher, types, F
from aiogram.filters import Command
from aiogram.fsm.storage.memory import MemoryStorage
from aiogram.fsm.state import StatesGroup, State
from aiogram.fsm.context import FSMContext

# --- НАСТРОЙКИ ---
API_TOKEN = '8616078594:AAFMO-LOw9WK0ZytfeoLMJjFnMbyzzf1kzM'
logging.basicConfig(level=logging.INFO)

bot = Bot(token=API_TOKEN)
storage = MemoryStorage()
dp = Dispatcher(storage=storage)


class BotState(StatesGroup):
    target_lang = State()


# --- КЛАВИАТУРА ---
def get_main_menu():
    kb = [
        [types.KeyboardButton(text="🇺🇸 На английский"), types.KeyboardButton(text="🇷🇺 На русский")],
        [types.KeyboardButton(text="👨‍💻 О разработчике")]
    ]
    return types.ReplyKeyboardMarkup(keyboard=kb, resize_keyboard=True)


# --- ОБРАБОТЧИКИ ---

@dp.message(Command("start"))
async def start_cmd(message: types.Message, state: FSMContext):
    await state.set_state(BotState.target_lang)
    await state.update_data(target_lang='en')

    start_text = (
        "<b>🌍 Бот-переводчик готов к работе!</b>\n\n"
        "🛠 <b>Технологии проекта:</b>\n"
        "• Язык: <b>Python 3.12</b>\n"
        "• Библиотека: <b>Aiogram 3.x</b>\n"
        "• Архитектура: <b>Local Test (PyCharm)</b>\n\n"
        "<i>Выберите направление перевода ниже:</i>"
    )
    await message.answer(start_text, reply_markup=get_main_menu(), parse_mode="HTML")


@dp.message(F.text == "👨‍💻 О разработчике")
async def about_dev(message: types.Message):
    dev_text = (
        "👨‍💻 <b>Информация о разработчике</b>\n\n"
        "<b>ФИО:</b> Холмурадов Амалбек\n"
        "<b>Образование:</b> Выпускник ТУИТ (TATU)\n"
        "<b>Специализация:</b> Python Backend Developer\n\n"
        "🔗 <b>Мой GitHub:</b> [ссылка]"
    )
    await message.answer(dev_text, parse_mode="HTML", disable_web_page_preview=True)


@dp.message(F.text == "🇺🇸 На английский")
async def set_en(message: types.Message, state: FSMContext):
    await state.update_data(target_lang='en')
    await message.answer("🔄 Режим: <b>На английский 🇺🇸</b>", parse_mode="HTML")


@dp.message(F.text == "🇷🇺 На русский")
async def set_ru(message: types.Message, state: FSMContext):
    await state.update_data(target_lang='ru')
    await message.answer("🔄 Режим: <b>На русский 🇷🇺</b>", parse_mode="HTML")


@dp.message(F.text == "Madina")
async def special_gift(message: types.Message):
    gif_url = "https://media4.giphy.com/media/v1.Y2lkPTc5MGI3NjExOWN4dTFvdHc5MHBwNGphcDQ3Ymp6Ym5tMDRpdmh4Y3JuanJ0aDZibCZlcD12MV9pbnRlcm5hbF9naWZfYnlfaWQmY3Q9Zw/o35sLcXzrteR4mrzLw/giphy.gif"
    await message.answer_animation(
        animation=gif_url,
        caption="🌸 <b>Специальное приветствие для Мадины!</b>",
        parse_mode="HTML"
    )


@dp.message()
async def translate_logic(message: types.Message, state: FSMContext):
    if not message.text: return
    wait_msg = await message.answer("⏳ Перевожу...")
    data = await state.get_data()
    lang = data.get('target_lang', 'en')

    try:
        res = ts.translate_text(message.text, to_language=lang, translator='google')
        await wait_msg.edit_text(f"🎬 <b>Результат:</b>\n\n<code>{res}</code>", parse_mode="HTML")
    except Exception as e:
        logging.error(f"Error: {e}")
        await wait_msg.edit_text("⚠️ Ошибка сервиса.")



async def main():
    print("🚀 Тестовый запуск в PyCharm...")
    await bot.delete_webhook(drop_pending_updates=True)
    await dp.start_polling(bot)


if __name__ == '__main__':
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("Бот выключен")