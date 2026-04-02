import os
import telebot
import google.generativeai as genai

# API Keys (Koyeb theke nibe)
TOKEN = os.environ.get('TELEGRAM_TOKEN')
GEMINI_KEY = os.environ.get('GEMINI_KEY')

genai.configure(api_key=GEMINI_KEY)
model = genai.GenerativeModel('gemini-1.5-flash')

bot = telebot.TeleBot(TOKEN)

@bot.message_handler(func=lambda message: True)
def handle_chat(message):
    try:
        # Personalization
        prompt = f"You are Rayhan's personal assistant. Be helpful. User says: {message.text}"
        response = model.generate_content(prompt)
        bot.reply_to(message, response.text)
    except Exception as e:
        print(f"Error: {e}")

bot.infinity_polling()