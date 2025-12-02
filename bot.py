from telebot import TeleBot, types
from Telegram_translated.translate import Translate_Text, Translated_file
import os
import dotenv

dotenv.load_dotenv()

token = os.getenv("Your_bot_token")

bot = TeleBot(token)
@bot.message_handler(commands=['start'])
def start(message):
    btn = types.KeyboardButton('Translate')
    btn2 = types.KeyboardButton('Translate File')
    bot.send_message(message.chat.id, "Welcome to the bot!")

@bot.message_handler(func=lambda message: True)
def echo_all(message):
    if message.text == 'Translate':
        msg = bot.send_message(message.chat.id, "Enter language code (e.g., 'hy'):")
        bot.register_next_step_handler(msg, get_language_code)
    elif message.text == 'Translate File':
        bot.send_message(message.chat.id, "Please send the file you want to translate.")

def get_language_code(message):
    lang_code = message.text.strip()
    msg = bot.send_message(message.chat.id, "Enter your text:")
    bot.register_next_step_handler(msg, lambda msg2: get_text(msg2, lang_code))


def get_text(message, lang_code):
    text = message.text.strip()

    translated_text = Translate_Text(text, lang_code)

    bot.send_message(message.chat.id,
                     f"Language: {lang_code}\nText: {text}")
    bot.send_message(message.chat.id, f"Translated Text: {translated_text}")


@bot.message_handler(content_types=['document'])
def handle_file(message):
    bot.send_message(message.chat.id, "Drop your file here.")
    file_info = bot.get_file(message.document.file_id)
    downloaded = bot.download_file(file_info.file_path)

    # Save file
    filename = message.document.file_name
    with open(filename, 'wb') as new_file:
        new_file.write(downloaded)

    # Ask which language to translate to
    msg = bot.send_message(message.chat.id, "Enter language code (e.g., 'en', 'hy', 'ru', 'fr'):")
    bot.register_next_step_handler(msg, lambda msg2: translate_user_file(msg2, filename))


def translate_user_file(message, filename):
    lang = message.text.strip()
    try:
        result = Translated_file(filename, lang)

        # Send the translated file
        with open(result, 'rb') as file:
            bot.send_document(message.chat.id, file)
        
        bot.send_message(message.chat.id, f"✓ File translated to {lang}")

    except Exception as e:
        bot.send_message(message.chat.id, f"Error: {e}")
bot.polling()
