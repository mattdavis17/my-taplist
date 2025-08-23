import json
from linecache import cache
from time import time

import redis

cache = redis.Redis(host="redis", port=6379)

def load_taplist(file_path):
    with open(file_path, "r") as f:
        return json.load(f)


def get_hit_count():
    retries = 5
    while True:
        try:
            return cache.incr('hits')
        except redis.exceptions.ConnectionError as exc:
            if retries == 0:
                raise exc
            retries -= 1
            time.sleep(0.5)