import telebot
from flask import Flask
from threading import Thread

# 1. WEB SUNUCUSU AYARI (Botun 7/24 açık kalması için şart)
app = Flask('')

@app.route('/')
def home():
    return "Bot 7/24 Aktif ve Calisiyor!"

def run():
    app.run(host='0.0.0.0', port=8080)

def keep_alive():
    t = Thread(target=run)
    t.start()

# 2. BOT BİLGİLERİN
TOKEN = "8450905878:AAHwUyVJvduFJx9BqNYht-Q6z6BE_sdPpjo"
GAME_URL = "https://gd.games/games/d1608f6a-358f-4ca1-9faa-e7a884f5cfca"
GAME_SHORT_NAME = "arrowfight"

bot = telebot.TeleBot(TOKEN)

# /start yazıldığında oyunu gönderen komut
@bot.message_handler(commands=['start', 'oyna'])
def send_game(message):
    try:
        bot.send_game(message.chat.id, GAME_SHORT_NAME)
    except Exception as e:
        print(f"Hata: {e}")

# 'Play' (Oyna) butonuna basıldığında oyunu açan fonksiyon
@bot.callback_query_handler(func=lambda call: call.game_short_name == GAME_SHORT_NAME)
def game_callback(call):
    bot.answer_callback_query(call.id, url=GAME_URL)

# 3. ÇALIŞTIRMA
if __name__ == "__main__":
    keep_alive() # Web sunucusunu başlatır
    print("Bot sunucu üzerinde başlatıldı...")
    bot.polling(none_stop=True) # Botu sürekli aktif tutar
  
