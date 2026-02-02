import redis
import json

redis_client = redis.Redis(
    host="localhost",
    port=6379,
    decode_responses=True
)

def push_message(queue_name, message):
    redis_client.lpush(queue_name, json.dumps(message))

def pop_message(queue_name):
    msg = redis_client.rpop(queue_name)
    return json.loads(msg) if msg else None
