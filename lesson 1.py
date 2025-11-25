# import telebot # сторонний модуль
# from telebot import types
#
# bot = telebot.TeleBot('8424461460:AAHRQvtZXTPzljV0QT76ScYYy8f49dokQxg')
#
#
# @bot.message_handler(commands=['start'])
# def start(message):
#     markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
#     btn1 = types.KeyboardButton('Поздороваться')
#     btn2 = types.KeyboardButton('Задать вопрос')
#     markup.add(btn1, btn2)
#     bot.send_message(message.chat.id, text='Выбери кнопки ниже!',reply_markup=markup)
#
#
# @bot.message_handler(content_types=['text'])
# def func(message):
#     if (message.text == 'Поздороваться'):
#         bot.send_message(message.chat.id, text=f'Привет ... {message.from_user.first_name} Я помощник Ментора')
#
#     elif (message.text == "Задать вопрос"):
#         markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
#         btn1 = types.KeyboardButton('Кто мой создатель?')
#         btn2 = types.KeyboardButton('Что я могу?')
#         btn3 = types.KeyboardButton('Вернуться в главное меню!')
#         markup.add(btn1, btn2, btn3)
#         bot.send_message(message.chat.id, text='Выбери вопрос', reply_markup=markup)
#
#     elif (message.text == 'Вернуться в главное меню!'):
#         markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
#         btn1 = types.KeyboardButton('Поздороваться')
#         btn2 = types.KeyboardButton('Задать вопрос')
#         markup.add(btn1, btn2)
#         bot.send_message(message.chat.id, text='Вы вернулись в главное меню!', reply_markup=markup)
#
#     elif (message.text == "Кто мой создатель?"):
#         bot.send_message(message.chat.id, text='Ваш создатель Сыймык!')
#
#     elif (message.text == "Что я могу?"):
#         markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
#         btn1 = types.KeyboardButton('Найти музыку')
#         btn2 = types.KeyboardButton('Найти фильм')
#         btn3 = types.KeyboardButton('Узнать погоду на сегодня')
#         btn4 = types.KeyboardButton('Минутка мотивации!')
#         btn5 = types.KeyboardButton('Вернуться в главное меню!')
#         markup.add(btn1, btn2, btn3, btn4, btn5)
#         bot.send_message(message.chat.id, text='Выбери кнопки ниже!', reply_markup=markup)
#
#     elif (message.text == "Найти музыку"):
#         bot.send_message(message.chat.id, text='Введите ваш запрос')

    # elif (message.text == "Найти фильм"):
    #     bot.send_message(message.chat.id, text='Введите ваш запрос')
    #
    # elif (message.text == "Узнать погоду на сегодня"):
    #     bot.send_message(message.chat.id, text='Погода прекраснооо как и ты!')
    #
    # elif (message.text == "Минутка мотивации!"):
    #     bot.send_message(message.chat.id, text='Если ты первый  - то ты первый!')
    #
    #
    # elif (message.text == 'Вернуться в главное меню!'):
    #     markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    #     btn1 = types.KeyboardButton('Поздороваться')
    #     btn2 = types.KeyboardButton('Задать вопрос')
    #     markup.add(btn1, btn2)
    #     bot.send_message(message.chat.id, text='Вы вернулись в главное меню!', reply_markup=markup)
    #
    #
    # else:
    #     bot.send_message(message.chat.id, text='Я вас не понимаю!')
    #














# bot.polling(none_stop=True)