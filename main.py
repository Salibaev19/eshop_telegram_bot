# import telebot
from decouple import config

#
token = config('TOKEN')
# bot = telebot.TeleBot(token)
#
# @bot.message_handler(commands=['start'])
# def start(message):
#     bot.send_message(message.chat.id,f'привет {message.from_user.first_name}')
#
# @bot.message_handler(commands=['id'])
# def id_function(message):
#     bot.send_message(message.chat.id,f'ваш id: {message.chat.id}')
#
#
# @bot.message_handlers(commands=['date'])
#
# bot.polling()
#
#
# import telebot
# from telebot import types
#
# token = 'ВАШ_ТОКЕН'
# bot = telebot.TeleBot(token)
#
# @bot.message_handler(commands=['start'])
# def start(message):
#     markup =
#     types.ReplyKeyboardMarkup(resize_keyboard=trupe)
#     btn1 = types.KeyboardButton("Видео")
#     btn2 = types.keyboardButton("Фото")
#     markup.add(btn1, btn2)
#     bot.send_message(message.chat.id, f"Привет {message.from_user.first_name}!", reply_markup=markup
#
# from telegram import ReplyKeyboardMarkup
#
# reply_keyboard = [['📝 Буйрутма берүү', '📦 Буйрутмаларды көрүү'],
#                       ['ℹ️ Маалымат']]
#
# markup = ReplyKeyboardMarkup(reply_keyboard, resize_keyboard=True)
#
# update.message.reply_text(
#         "Тандоо жасаңыз:",
#         reply_markup=markup
#     )
#

# import telebot
# from telebot import types
# from datetime import datetime
#
# token = "7647871574:AAHyJRP4V6p4rYy-oMYDXvFcNKR9iS0Lv6Q"
# bot = telebot.TeleBot(token)
#
#
# @bot.message_handler(commands=['start'])
# def start(message):
#     markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
#     btn1 = types.KeyboardButton("/id")
#     btn2 = types.KeyboardButton("/date")
#     btn3 = types.KeyboardButton("/info")
#     markup.add(btn1, btn2, btn3)
#
#     bot.send_message(message.chat.id, f"Салам, {message.from_user.first_name}!\nТандоо жасаңыз:", reply_markup=markup)
#
#
# @bot.message_handler(commands=['id'])
# def id_function(message):
#     bot.send_message(message.chat.id, f"Сиздин ID: {message.chat.id}")
#
#
# @bot.message_handler(commands=['date'])
# def date_function(message):
#     now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
#     bot.send_message(message.chat.id, f"Бүгүнкү дата: {now}")
#
#
# @bot.message_handler(commands=['info'])
# def info_function(message):
#     bot.send_message(message.chat.id, "Бул бот тестирлөө максатында түзүлгөн. Командалар аркылуу маалымат алсаңыз болот.")
#
#
# bot.polling()
