import asyncio, os
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
from redis_client import get_cart, save_cart  # Импорт функций работы с Redis

import os

BOT_TOKEN = os.environ.get("BOT_TOKEN")
ADMIN_CHAT_ID = int(os.environ.get("ADMIN_CHAT_ID"))
REDIS_HOST = os.environ.get("REDIS_HOST", "localhost")
REDIS_PORT = int(os.environ.get("REDIS_PORT", 6379))

# ==== ИНИЦИАЛИЗАЦИЯ ====
bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()

# ==== ХЭНДЛЕРЫ ====

# Старт бота
@dp.message(Command("start"))
async def start_handler(message: types.Message):
    user_id = message.from_user.id
    # Создаём пустую корзину, если её нет
    cart = await get_cart(user_id)
    if cart is None:
        await save_cart(user_id, [])
    await message.answer(
        "✅ Royal Shop запущен!\n"
        "Используйте Mini App для выбора товаров."
    )

# Показ корзины
@dp.message(Command("cart"))
async def show_cart(message: types.Message):
    user_id = message.from_user.id
    cart = await get_cart(user_id)
    if not cart:
        await message.answer("🛒 Ваша корзина пуста.")
        return

    text = "🛒 Ваша корзина:\n"
    total = 0
    for i, item in enumerate(cart, 1):
        text += f"{i}. {item['name']} — {item['price']} ₽\n"
        total += item['price']
    text += f"\n💰 К оплате: {total} ₽"
    await message.answer(text)

# ==== ФУНКЦИЯ ДЛЯ MINI APP ====
# Когда Mini App POST /api/order → вызывается эта функция
async def handle_order(user_id: int, cart: list, total: float):
    # Отправляем администратору уведомление
    msg = f"🛒 Новый заказ!\nUser: {user_id}\nСумма: {total} ₽\nТовары:\n"
    for item in cart:
        msg += f"• {item['name']} — {item['price']} ₽\n"
    await bot.send_message(ADMIN_CHAT_ID, msg)
    # Очистка корзины пользователя
    await save_cart(user_id, [])

# ==== ЗАПУСК БОТА ====
async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
