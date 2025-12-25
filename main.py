# import telebot
# from telebot import types
#
# TOKEN = "8244652227:AAFxKl8e-kdvJAXWVNpeOodx5V_evCOF7WU"
# bot = telebot.TeleBot(TOKEN)
#
# @bot.message_handler(commands=['start'])
# def start(message):
#     markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
#     btn1 = types.KeyboardButton('Башня Бурана')
#     btn2 = types.KeyboardButton('Парк Панфилова')
#     btn3 = types.KeyboardButton('Исторический музей')
#     markup.add(btn1, btn2, btn3)
#     bot.send_message(message.chat.id, "Добро пожаловать, нажмите любую кнопку: ", reply_markup=markup)
# @bot.message_handler(func=lambda message: True)
# def reply(message):
#     if message.text == 'Башня Бурана':
#         photo=open('images.jpg', 'rb')
#         bot.send_photo(message.chat.id, photo)
#
#     elif message.text == 'Парк Панфилова':
#         bot.send_photo(message.chat.id,"tr.jpg")
#
#     elif message.text == 'Исторический музей':
#        bot.send_photo(message.chat.id, "hy.jpg")
#
#     else:
#         bot.send_message(message.chat.id, "Нажмите любую кнопку")
#
# bot.polling()

# import telebot
# from telebot import types
#
# TOKEN = '8244652227:AAFxKl8e-kdvJAXWVNpeOodx5V_evCOF7WU'
# bot = telebot.TeleBot(TOKEN)
#
# @bot.message_handler(commands=['start'])
# def start(message):
#     markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
#     btn1 = types.KeyboardButton('Машина продаж')
#     btn2 = types.KeyboardButton('Сколько стоить?')
#     btn3 = types.KeyboardButton('BMW')
#     btn4 = types.KeyboardButton('Mercedes-Benz')
#     btn5 = types.KeyboardButton('Audi')
#     btn6 = types.KeyboardButton('Lexus')
#     btn7 = types.KeyboardButton('Адрес')
#     btn8 = types.KeyboardButton('Наши соцсети')
#     markup.add(btn1, btn2, btn3, btn4, btn5, btn6, btn7, btn8)
#
#     bot.send_message( message.chat.id,"Добро пожаловать, нажмите любую кнопку:",reply_markup=markup)
# @bot.message_handler(func=lambda message: True)
# def reply(message):
#     if message.text == 'Машина продаж':
#         bot.send_message(message.chat.id, "1.BMW \n"
#                                                "2.Mercedes-Benz \n"
#                                                "3.Audi \n"
#                                                "4.Lexus \n")
#     elif message.text == 'Сколько стоить?':
#         bot.send_message(message.chat.id, "BMW-25 000$ \n"
#                                                "Mercedes-Benz-30 000$ \n"
#                                                "Audi-15 000$ \n"
#                                                "Lexus-50 000$ \n")
#     elif message.text == 'BMW':
#         photo = open('fg.jpg', 'rb')
#         bot.send_photo(message.chat.id, photo )
#
#     elif message.text == 'Mercedes-Benz':
#         photo = open('as.jpg', 'rb')
#         bot.send_photo(message.chat.id, photo )
#
#     elif message.text == 'Audi':
#         photo = open('ad.jpg', 'rb')
#         bot.send_photo(message.chat.id, photo )
#
#     elif message.text == 'Lexus':
#         photo = open('af.jpg', 'rb')
#         bot.send_photo(message.chat.id, photo )
#
#     elif message.text == 'Адрес':
#         markup = types.InlineKeyboardMarkup(row_width=1)
#         btn1 = types.InlineKeyboardButton(text='Наш адрес',url='https://2gis.kg/bishkek/firm/70000001097400210')
#         markup.add(btn1)
#         bot.send_message(message.chat.id,"Номер телефона: +996 507 127 795 ",reply_markup=markup)
#
#     elif message.text == 'Наши соцсети':
#         markup = types.InlineKeyboardMarkup(row_width=3)
#         btn1 = types.InlineKeyboardButton(text='Инстаграм',url='https://www.instagram.com/baha_avto777bishkek2/?hl=ru')
#         btn2 = types.InlineKeyboardButton(text='Телеграм',url='https://t.me/baha_777_avto')
#         btn3 = types.InlineKeyboardButton(text='Тикток', url='https://www.tiktok.com/@baxa.777avto')
#         markup.add(btn1, btn2, btn3)
#
#         bot.send_message(message.chat.id,"Наши соцсети:",reply_markup=markup)
#     else:
#         bot.send_message(message.chat.id, "Нажмите любую кнопку")
#
# bot.polling()





