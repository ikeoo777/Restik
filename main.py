from flask import Flask
import os
import threading
import telebot

bot = telebot.TeleBot('8759217728:AAGrqFTNSWRIEsYZPmVHqCUmNh_iId04FrI')
app = Flask(__name__)


@app.route('/')
def index():
  return 'OK'


def run():
  app.run(host='0.0.0.0', port=int(os.environ.get('PORT', 5000)))


threading.Thread(target=run).start()

bot.polling()
