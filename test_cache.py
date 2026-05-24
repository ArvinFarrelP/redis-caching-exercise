import time
from weather_api import get_weather

start = time.time()

result1 = get_weather("Jakarta")

time1 = time.time() - start

print("First call:")
print(result1)
print(f"Time: {time1:.2f}s")


start = time.time()

result2 = get_weather("Jakarta")

time2 = time.time() - start

print("\nSecond call (cached):")
print(result2)
print(f"Time: {time2:.4f}s")
