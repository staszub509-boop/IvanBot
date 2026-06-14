# bot.register_next_step_handler(message, on_click)

# def on_click(message):
#     if message.text == 'Перейти на сайт':
#         bot.send_message(message.chat.id, 'Website is open')
#     elif message.text == 'Удалить фото':
#         bot.send_message(message.chat.id, 'Delete')

# @bot.message_handler()
# def info(message):
#     if message.text.lower() == 'привет':
#         bot.send_message(message.chat.id, f'Здоров, {message.from_user.first_name} {message.from_user.last_name}')
#     elif message.text.lower() == 'id':
#         bot.reply_to(message, f'ID: {message.from_user.id}')

# @bot.message_handler(commands=['start'])
# def main(message):
#     bot.send_message(message.chat.id, f'Здоров, {message.from_user.first_name} {message.from_user.last_name}')

# import telebot
# import sqlite3

# bot = telebot.TeleBot('8307604761:AAF7YgYm3yff4ctVBxhD0NZzxfviOR316Yk')
# name = None

# @bot.message_handler(commands=['start'])
# def start(message):
#     conn = sqlite3.connect('wwww.sql')
#     cur = conn.cursor()

#     cur.execute('CREATE TABLE IF NOT EXISTS users (id int auto_increment primary key, name varchar(50), pass varchar(50))')
#     conn.commit()
#     cur.close()
#     conn.close()


#     bot.send_message(message.chat.id, 'Здоров зара тебе зарегаю! Давай шо ти як не свій напиши мені своє Імя')
#     bot.register_next_step_handler(message, user_name)


# def user_name(message):
#     global name
#     name = message.text.strip()
#     bot.send_message(message.chat.id, 'Братку пароль давай пиши')
#     bot.register_next_step_handler(message, user_pass)

# def user_pass(message):
#     password = message.text.strip()

#     conn = sqlite3.connect('wwww.sql')
#     cur = conn.cursor()

#     cur.execute("INSERT INTO users (name, pass) VALUES ('%s', '%s')" % (name, password))
#     conn.commit()
#     cur.close()
#     conn.close()

#     markup = telebot.types.InlineKeyboardMarkup()
#     markup.add(telebot.types.InlineKeyboardButton('Список кентів', callback_data='users'))
#     bot.send_message(message.chat.id, 'Ти зарегестрірувався, Бог з нами', reply_markup=markup)
    


# @bot.callback_query_handler(func=lambda call: True)
# def callback(call):
#     conn = sqlite3.connect('wwww.sql')
#     cur = conn.cursor()

#     cur.execute('SELECT * FROM users')
#     users = cur.fetchall()

#     info = ''
#     for el in users:
#         info += f'Имя: {el[1]}, пароль: {el[2]}\n'

#     cur.close()
#     conn.close()

#     bot.send_message(call.message.chat.id, info)

# bot.polling(none_stop=True)

# , пароль: {el[2]}\n'