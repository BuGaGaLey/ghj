import os
from telegram.ext import Updater, CommandHandler, MessageHandler, Filters
#вводное сообщение
def start(update, context):
    context.bot.send_message(chat_id=update.effective_chat.id, text="Добро пожаловать на наш аукцион!")

def bid(update, context):
    bid_value = update.message.text.split()[1]
    # Обработка ставки
    context.bot.send_message(chat_id=update.effective_chat.id, text=f"Вы сделали ставку на {bid_value}!")

def main():
    updater = Updater(token=os.getenv("TELEGRAM_BOT_TOKEN"), use_context=True)
    dispatcher = updater.dispatcher

    start_handler = CommandHandler('start', start)
    dispatcher.add_handler(start_handler)

    bid_handler = MessageHandler(Filters.regex(r'^/bid'), bid)
    dispatcher.add_handler(bid_handler)

    updater.start_polling()

if __name__ == '__main__':
    main()