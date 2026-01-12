import redis.asyncio as redis
import json

# Настройка Redis
redis_client = redis.Redis(host="localhost", port=6379, decode_responses=True)

# Получение корзины пользователя
async def get_cart(user_id: int):
    data = await redis_client.get(f"cart:{user_id}")
    return json.loads(data) if data else []

# Сохранение корзины пользователя
async def save_cart(user_id: int, cart: list):
    await redis_client.set(f"cart:{user_id}", json.dumps(cart))
