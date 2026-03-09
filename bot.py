import json
import os
import telegram

TOKEN = os.environ.get('TOKEN')
bot = telegram.Bot(token=TOKEN)

def handler(event, context):
    try:
        body = json.loads(event['body'])
        update = telegram.Update.de_json(body, bot)
        
        if update.message and update.message.text == '/start':
            bot.send_message(chat_id=update.effective_chat.id, text="Привет! Я бот на Netlify!")
        elif update.message:
            bot.send_message(chat_id=update.effective_chat.id, text=f"Ты написал: {update.message.text}")
        
        return {'statusCode': 200, 'body': json.dumps({'ok': True})}
    except:
        return {'statusCode': 500, 'body': json.dumps({'ok': False})}
