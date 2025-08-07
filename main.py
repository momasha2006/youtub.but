import telebot
from pytubefix import YouTube
import os
from config import API_TOKEN

bot=telebot.TeleBot(API_TOKEN)

@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.reply_to(message, "welcome to youtube downloder bot.")

@bot.message_handler(func=lambda message: True, content_types='text')
def url_hendler (message):
    url=message.text
    print(f"Received URL : {url}")
    try:
        yt=YouTube(url)
        bot.reply_to(message, "selact the quality", reply_markup=quality_markup(yt))
    except Exception as e: 
        print(f"Error: {e}")
        bot.reply_to(message, "Invalid youtube URL. Please try again with a valid link.")

def quality_markup(yt):
    markup=telebot.types.InlineKeyboardMarkup()
    streams=yt.streams.filter(mime_type="video/mp4")

    print(streams)
    for stream in streams:
        resolution = stream.resolution
        button_text=f'{resolution}-{stream.mime_type}'
        callback_data=f'{stream.itag}|{yt.watch_url}'
        button=telebot.types.InlineKeyboardButton(button_text,callback_data=callback_data   )
        markup.add(button)

    return markup


bot.polling()
