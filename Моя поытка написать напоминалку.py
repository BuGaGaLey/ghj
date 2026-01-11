import logging
import time
import asyncio
from aiogram import Bot, Dispatcher, executor, types
# начало балета


# вторая часть балета
Token = '6204255300:AAGWhdwnl4vbg9F_Z7aRskj0FE4F51rjo1I'
MSG = "Пора программировать, {}!"
logging.basicConfig(level=logging.INFO)
# это экземпляры для удобства
bot = Bot(token=Token)
dp = Dispatcher(bot=bot)
# функционал из диспетчера
@dp.message_handler(commands=['start'])
#обработка
async def start_handler(message: types.Message):
    #имена этого гада)
    user_id = message.from_user.id
    user_name = message.from_user.first_name
    user_full_name = message.from_user.full_name
    # инфа в логах
    logging.info(f'{user_id} {user_full_name} {time.asctime()}')
    await message.reply(f"Коничива, {user_full_name}!")

    for i in range(7):
        await asyncio.sleep(60*60*24)
        await bot.send_message(user_id, MSG.format(user_name))

#финал балета
if __name__ == '__main__':
    executor.start_polling(dp)
