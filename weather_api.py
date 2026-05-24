import requests
import time
import redis
import json

redis_client = redis.Redis(
    host="localhost",
    port=6379,
    decode_responses=True
)


def get_weather(city):
    cache_key = f"weather:{city}"

    cached_data = redis_client.get(cache_key)

    if cached_data:
        print("Cache hit")
        return json.loads(cached_data)

    print("Cache miss")

    time.sleep(2)

    weather_data = {
        "city": city,
        "temperature": 30,
        "condition": "Sunny"
    }

    redis_client.setex(
        cache_key,
        300,
        json.dumps(weather_data)
    )

    return weather_data
