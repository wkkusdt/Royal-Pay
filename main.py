from fastapi import FastAPI
from pydantic import BaseModel
from typing import List
from bot import bot, ADMIN_CHAT_ID
import asyncio

app = FastAPI()

class OrderItem(BaseModel):
    name: str
    price: float

class Order(BaseModel):
    user_id: int
    cart: List[OrderItem]
    total: float

@app.post("/api/order")
async def create_order(order: Order):
    msg = f"Новый заказ!\nПользователь: {order.user_id}\nСумма: {order.total} ₽\nТовары:\n"
    msg += "\n".join([f"{i.name} — {i.price} ₽" for i in order.cart])
    await bot.send_message(chat_id=ADMIN_CHAT_ID, text=msg)
    return {"status":"success"}
