# import telebot
# import webbrowser
# from telebot import types

# bot = telebot.TeleBot('8307604761:AAF7YgYm3yff4ctVBxhD0NZzxfviOR316Yk')

# @bot.message_handler(commands=['start'])
# def start(message):
#     markup = types.ReplyKeyboardMarkup()
#     btn1 = types.KeyboardButton('/start')
#     btn2 = types.KeyboardButton('/audio')
#     markup.row(btn1, btn2)
#     btn3 = types.KeyboardButton('/help')
#     btn4 = types.KeyboardButton('/site')
#     btn5 = types.KeyboardButton('/ID')
#     markup.row(btn3, btn4,btn5)
#     bot.send_message(message.chat.id, f'Здоров, {message.from_user.first_name} {message.from_user.last_name}', reply_markup=markup)
#     file = open('./photo.jfif', 'rb')
#     bot.send_photo(message.chat.id, file, reply_markup=markup)
 

# @bot.message_handler(commands=['site', 'website'])
# def site(message):
#     webbrowser.open('https://Google.com')

# @bot.message_handler(commands=['help'])
# def main(message):
#     bot.send_message(message.chat.id, '<b>Васьок</b>, шо случиллось ось список команд які тобі допоможуть з <em>орієнтованням</em>', parse_mode='html')

# @bot.message_handler(commands=['ID'])
# def ID(message):
#     bot.send_message(message.chat.id, f'ID: {message.from_user.id}')

# @bot.message_handler(commands=['audio'])
# def audio(message):
#     markup = types.InlineKeyboardMarkup()
#     markup.add(types.InlineKeyboardButton('/audio'))
#     file = open('./audio.mp3', 'rb')
#     bot.send_audio(message.chat.id, file, reply_markup=markup)

# @bot.message_handler(content_types=['photo'])
# def get_photo(message):
#     markup = types.InlineKeyboardMarkup()
#     btn1 = types.InlineKeyboardButton('Перейди сюди та найди ліпше бо то херня', url='https://google.com')
#     markup.row(btn1)
#     btn2 = types.InlineKeyboardButton('Удали нафіг', callback_data='delete')
#     btn3 = types.InlineKeyboardButton('Поміняти текст', callback_data='edit')
#     markup.row(btn2, btn3)
#     bot.reply_to(message, 'Нє нефайно херня!', reply_markup=markup)


# @bot.callback_query_handler(func=lambda callback: True)
# def callback_message(callback):
#     if callback.data == 'delete':
#         bot.delete_message(callback.message.chat.id, callback.message.message_id -1)
#     elif callback.data == 'edit':
#         bot.edit_message_text('Може бути', callback.message.chat.id, callback.message.message_id)




# bot.polling(none_stop=True)


