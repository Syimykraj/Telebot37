import telebot # сторонний модуль
from telebot import types

bot = telebot.TeleBot('8424461460:AAHRQvtZXTPzljV0QT76ScYYy8f49dokQxg')


@bot.message_handler(commands=['start'])
def start(message):
    t = f'Привет {message.from_user.first_name}! Нажми чтобы увидеть своё /photo,'
    bot.send_message(message.chat.id, t)


#2
# @bot.message_handler(commands=['help'])
# def help(message):
#     r = (f'Доступные команды:\n/start - начать работу\n/help - помощь\n/info - информация о боте\n/settings - настройки\n/ping - проверка, работает ли бот.')
#     bot.send_message(message.chat.id, r)
#
#
#
# @bot.message_handler(commands=['info'])
# def info(message):
#     a = f'Я — пример Telegram-бота, созданный для демонстрации базовых команд.'
#     bot.send_message(message.chat.id, a)


# @bot.message_handler(commands=['settings'])
# def settings(message):
#     w = f'Выбери параметр:\n1. Язык\n2. Уведомления\n3. Тема'
#     if w == 1:
#         bot.send_message(f'1.Английский язык\n2.Русский язык\n3.Кыргызский язык')
#         if w == 1:
#             bot.send_message(message.chat.id, 'Вы выбрали англо')
#         elif w == 2:
#          bot.send_message(message.chat.id, w)


# @bot.message_handler(commands=['ping'])
# def ping(message):
#     s = f'Pong! 🏓 Бот активен.'
#     bot.send_message(message.chat.id, s)

# 3
@bot.message_handler(commands=['photo'])
def send_photo(message):
    bot.send_photo(
        message.chat.id,
        photo="https://yt3.googleusercontent.com/ytc/AIdro_mpIlI1npZMSqeznVgUsLG-jNegrWFNcl_wS_meYm_ruQ=s900-c-k-c0x00ffffff-no-rj",
        caption="Вот ваше фото! "
    )

# @bot.message_handler(commands=['start'])
# def start(message):
#     t = f'Привет {message.from_user.first_name}!'
#     bot.send_message(message.chat.id, t)
#
# @bot.message_handler(content_types=['text'])
# def set_user(message):
#     if message.text == 'Hi':
#         bot.send_message(message.chat.id, 'Кандайсын алтышка')
#     elif message.text == 'Pic':
#         bot.send_photo(message.chat.id, open('media/image/photo_2025-11-20_23-34-16.jpg', 'rb'))
#     else:
#         bot.send_message(message.chat.id, "я вас не понимаю")
#










bot.polling(none_stop=True)