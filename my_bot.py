import telebot

bot = telebot.TeleBot('8124480499:AAEnHSsRKVnpftlxwleU2rCdhVz3-3tl5Sk')

@bot.message_handler(commands=['start'])
def start(message):
    bot.send_message(message.chat.id, 'Привет дорогуша')
















bot.polling(none_stop=True)