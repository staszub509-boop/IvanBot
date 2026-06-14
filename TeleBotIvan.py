import telebot
import sqlite3 
import webbrowser
from telebot import types

bot = telebot.TeleBot('8307604761:AAF7YgYm3yff4ctVBxhD0NZzxfviOR316Yk')
name = None

@bot.message_handler(commands=['start'])
def start(message):
    conn = sqlite3.connect('wwww.sql')
    cur = conn.cursor()

    cur.execute('CREATE TABLE IF NOT EXISTS users (id int auto_increment primary key, name varchar(50), pass varchar(50))')
    conn.commit()
    cur.close()
    conn.close()


    bot.send_message(message.chat.id, 'Здоров зара тебе зарегаю! Давай шо ти як не свій напиши мені своє Імя')
    bot.register_next_step_handler(message, user_name)


def user_name(message):
    global name
    name = message.text.strip()
    bot.send_message(message.chat.id, 'Братку пароль давай пиши')
    bot.register_next_step_handler(message, user_pass)

def user_pass(message):
    password = message.text.strip()

    conn = sqlite3.connect('wwww.sql')
    cur = conn.cursor()

    cur.execute("INSERT INTO users (name, pass) VALUES ('%s', '%s')" % (name, password))
    conn.commit()
    cur.close()
    conn.close()

    
    markup = types.InlineKeyboardMarkup()
    markup.add(types.InlineKeyboardButton('Список кентів', callback_data='users'))
    bot.send_message(message.chat.id, 'Ти зарегестрірувався, Бог з нами:\nЩоб продовжити чат напиши команду /next', reply_markup=markup)


@bot.callback_query_handler(func=lambda call: True)
def callback(call):
    conn = sqlite3.connect('wwww.sql')
    cur = conn.cursor()

    cur.execute('SELECT * FROM users')
    users = cur.fetchall()

    info = ''
    for el in users:
        info += f'Имя: {el[1]}\n'

    cur.close()
    conn.close()

    bot.send_message(call.message.chat.id, info)

@bot.message_handler(commands=['next'])
def start(message):
    markup = types.ReplyKeyboardMarkup()
    btn1 = types.KeyboardButton('/help')
    btn2 = types.KeyboardButton('/ID')
    markup.row(btn1,btn2)
    bot.send_message(message.chat.id, f'Здоров, {message.from_user.first_name} {message.from_user.last_name}', reply_markup=markup)

@bot.message_handler(commands=['ID'])
def ID(message):
    bot.send_message(message.chat.id, f'ID: {message.from_user.id}')


@bot.message_handler(commands=['help'])
def main(message):
    bot.send_message(message.chat.id, 'Що такоє, шо ся стало давай я тобі допоможу:\nОсь список команд які тобі допоможуть')



bot.polling(none_stop=True)