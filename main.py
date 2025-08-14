import telebot
from telebot import types

# Токен твоего бота
TOKEN = "8274372091:AAGNBbGl-Ax8a66Dbxur6xMMmDBG1auljcM"
bot = telebot.TeleBot(TOKEN)

# Список историй и персонажей
stories = {
    "Путь валькирии": [
        "💚 Персонаж 1",
        "❤️ Персонаж 2",
        "💚 Персонаж 3"
    ],
    "Секрет небес": [
        "💚 Персонаж А",
        "❤️ Персонаж Б",
        "💚 Персонаж В"
    ],
    "Другая история": [
        "💚 Персонаж X",
        "❤️ Персонаж Y"
    ]
}

# Текст приветствия
welcome_text = (
    "•《СПИСОК ПЕРСОНАЖЕЙ》•\n"
    "💚 — свободен\n"
    "❤️ — занят\n\n"
    "❤️ Шепфамалум — владелец\n"
    "❤️ Шепфа — совладелец\n\n"
    "👇ЖМИ НА ИСТОРИЮ👇"
)

# Команда /start
@bot.message_handler(commands=["start"])
def start(message):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    for story in stories.keys():
        markup.add(story)
    bot.send_message(message.chat.id, welcome_text, reply_markup=markup)

# Обработка нажатий на кнопки
@bot.message_handler(func=lambda message: message.text in stories.keys())
def show_characters(message):
    characters_list = "\n".join(stories[message.text])
    bot.send_message(message.chat.id, f"📜 {message.text}\n\n{characters_list}")

# Запуск бота
bot.polling(none_stop=True)
