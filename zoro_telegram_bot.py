import os
import telebot
from openai import OpenAI

# 🔐 Environment variables
BOT_TOKEN = os.getenv("8649351855:AAEPdToqKcsltf56JShvaeaP6wRxfgug4ms")
API_KEY = os.getenv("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")

if not BOT_TOKEN or not API_KEY:
    raise ValueError("BOT_TOKEN aur API_KEY environment variables me set karo")

bot = telebot.TeleBot(BOT_TOKEN)
client = OpenAI(api_key=API_KEY)

# 🗡️ Trigger word: "zoro"
@bot.message_handler(func=lambda message: True)
def reply(message):
    if not message.text:
        return

    text = message.text.lower()

    if "zoro" in text:
        try:
            response = client.chat.completions.create(
                model="gpt-4.1-mini",
                messages=[
                    {
                        "role": "system",
                        "content": "Reply in simple Hinglish like a normal human friend."
                    },
                    {
                        "role": "user",
                        "content": message.text
                    }
                ]
            )

            bot.reply_to(message, response.choices[0].message.content)

        except Exception as e:
            bot.reply_to(message, "Error: " + str(e))

# ▶️ Start bot
bot.polling(none_stop=True)
