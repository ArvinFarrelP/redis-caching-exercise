# Redis Caching Exercise

Simple Redis caching implementation using Python.

---

# Features

- Redis caching
- Cache expiration (TTL 300 seconds)
- Faster API response
- Cache hit & cache miss demonstration
- Docker Redis integration

---

# Technologies Used

| Technology     | Purpose                   |
| -------------- | ------------------------- |
| Python         | Main programming language |
| Redis          | In-memory caching         |
| Docker Compose | Redis container           |
| Requests       | Simulated API request     |

---

# Installation

## Start Redis Container

```bash
docker-compose up -d
```

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

# Run Testing

```bash
python test_cache.py
```

---

# Example Output

```text
Cache miss

First call:
{'city': 'Jakarta', 'temperature': 30, 'condition': 'Sunny'}
Time: 2.01s

Cache hit

Second call (cached):
{'city': 'Jakarta', 'temperature': 30, 'condition': 'Sunny'}
Time: 0.0016s
```

---

# Redis Commands Used

## Show Cache Key

```bash
KEYS *
```

Example:

```text
1) "weather:Jakarta"
```

## Check Cache Expiration

```bash
TTL weather:Jakarta
```

---

# How Caching Works

1. Application checks Redis cache first
2. If cache exists → return cached data
3. If cache does not exist:
   - Simulate slow API call
   - Save result to Redis
   - Return response
4. Cache automatically expires after 300 seconds

---

# Why Response Time Is Different

The first request is slower because the application simulates an external API request using `time.sleep(2)`.

The second request is much faster because the data is retrieved directly from Redis memory instead of calling the API again.

---

# Benefits of Caching

- Faster response time
- Reduced server load
- Better application performance
- Reduced repeated API calls

---

# When Cache Should Not Be Used

Caching should not be used for:

- Real-time financial data
- Frequently changing data
- Sensitive/private information
- Data that must always be up-to-date

---

# Screenshots

## Cache Test Result

![Cache Test](img/cache-test-result.png)

## Redis Keys

![Redis Keys](img/redis-keys.png)

## Redis Container Running

![Redis Container Running](img/docker-redis-running.png)

## Docker Desktop Overview

![Docker Desktop](img/docker-desktop-running.png)

---

# Project Structure

```text
redis-caching-exercise/
│
├── weather_api.py
├── test_cache.py
├── requirements.txt
├── docker-compose.yml
├── cache_report.md
├── README.md
└── img/
```

---

# Author

Arvin Farrel Pramuditya
