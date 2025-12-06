from aiogram.types import ReplyKeyboardMarkup, KeyboardButton

menu_keyboard = ReplyKeyboardMarkup(
    keyboard=[
        [
            KeyboardButton(text="📚 Ma'lumotlarni Olish"),
            KeyboardButton(text="ℹ️ Yordam")
        ],
        [
            KeyboardButton(text="⚙️ Sozlamalar"),
            KeyboardButton(text="👨‍💼 Admin bilan aloqa")
        ]
    ],
    resize_keyboard=True
)
