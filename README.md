<div align="center">

# 🌍 Aml Telegram Bot

**Бот-переводчик на русский и английский прямо в Telegram**

<img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python">
<img src="https://img.shields.io/badge/aiogram_3-2CA5E0?style=for-the-badge&logo=telegram&logoColor=white" alt="aiogram 3">

[Возможности](#features) · [Запуск](#setup) · [Как пользоваться](#usage) · [Дорожная карта](#roadmap)

</div>

---

<a id="features"></a>

## ✨ Возможности

- Перевод любого текстового сообщения на английский или русский.
- Переключение направления кнопками.
- Раздел с информацией о разработчике.
- Сообщение об ошибке, если сервис перевода недоступен.

## 🧰 Стек

| Задача | Инструмент |
|---|---|
| Telegram Bot API | aiogram 3, long polling |
| Перевод | библиотека `translators` (движок Google) |
| Состояние пользователя | FSM в памяти |

<a id="setup"></a>

## 🚀 Запуск

Нужны Python 3.10+ и токен бота от [@BotFather](https://t.me/BotFather).

```bash
git clone https://github.com/AmlDev887/Aml-Telegram-Bot.git
cd Aml-Telegram-Bot
python -m venv .venv
source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

Передайте токен через переменную окружения и запустите бота:

```bash
export BOT_TOKEN="ваш_токен"   # PowerShell: $env:BOT_TOKEN="ваш_токен"
python tg_bot.py
```

<a id="usage"></a>

## 💬 Как пользоваться

1. Отправьте боту `/start`.
2. Выберите «🇺🇸 На английский» или «🇷🇺 На русский».
3. Напишите текст и получите перевод.

По умолчанию бот переводит на английский.

## 🗂 Структура

```
tg_bot.py          бот-переводчик
models.py          черновик админ-панели (пока не подключён)
requirements.txt   зависимости
```

<a id="roadmap"></a>

## 🗺 Дорожная карта

- [ ] Вынести перевод из event loop
- [ ] Экранировать HTML в ответах
- [ ] Подключить админ-панель и базу данных
- [ ] Сохранять выбранный язык между перезапусками
- [ ] Тесты и Docker

---

<div align="center">

Автор: <a href="https://github.com/AmlDev887">AmlDev887</a>

</div>
